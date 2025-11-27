from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.contrib import messages
from django.http import JsonResponse
from .models import Task
from .forms import TaskForm


class TaskListView(View):
    """Display all tasks with filtering options."""
    
    def get(self, request):
        filter_by = request.GET.get('filter', 'all')
        
        if filter_by == 'completed':
            tasks = Task.objects.filter(completed=True)
        elif filter_by == 'pending':
            tasks = Task.objects.filter(completed=False)
        else:
            tasks = Task.objects.all()
        
        context = {
            'tasks': tasks,
            'filter': filter_by,
        }
        return render(request, 'todos/task_list.html', context)


class TaskCreateView(View):
    """Create a new task."""
    
    def get(self, request):
        form = TaskForm()
        return render(request, 'todos/task_form.html', {'form': form, 'action': 'Create'})
    
    def post(self, request):
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save()
            messages.success(request, f'Task "{task.title}" created successfully!')
            return redirect('task_list')
        return render(request, 'todos/task_form.html', {'form': form, 'action': 'Create'})


class TaskDetailView(View):
    """Display details of a single task."""
    
    def get(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        return render(request, 'todos/task_detail.html', {'task': task})


class TaskUpdateView(View):
    """Edit an existing task."""
    
    def get(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        form = TaskForm(instance=task)
        return render(request, 'todos/task_form.html', {'form': form, 'task': task, 'action': 'Edit'})
    
    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, f'Task "{task.title}" updated successfully!')
            return redirect('task_detail', pk=pk)
        return render(request, 'todos/task_form.html', {'form': form, 'task': task, 'action': 'Edit'})


class TaskDeleteView(View):
    """Delete a task."""
    
    def get(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        return render(request, 'todos/task_confirm_delete.html', {'task': task})
    
    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task_title = task.title
        task.delete()
        messages.success(request, f'Task "{task_title}" deleted successfully!')
        return redirect('task_list')


class TaskToggleCompleteView(View):
    """Mark a task as completed or pending."""
    
    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task.completed = not task.completed
        task.save()
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'status': 'success',
                'completed': task.completed,
                'message': f'Task marked as {"completed" if task.completed else "pending"}!'
            })
        
        messages.success(request, f'Task marked as {"completed" if task.completed else "pending"}!')
        return redirect('task_detail', pk=pk)
