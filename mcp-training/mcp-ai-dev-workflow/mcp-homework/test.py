"""
Simple test harness for the Jina Reader tool.

Run:
    python test.py

It will fetch the Markdown for a sample URL and print the first 800 characters.
You can change `TEST_URL` below to try other sites.
"""
from jina_reader import fetch_markdown, JinaReaderError

# Example target. Feel free to modify to something else (e.g., your own URL).
TEST_URL = "https://github.com/alexeygrigorev/minsearch"

if __name__ == "__main__":
    print(f"Fetching Markdown for: {TEST_URL}")
    try:
        md = fetch_markdown(TEST_URL)
        preview = md[:800]
        print("\n--- Markdown preview (first 800 chars) ---\n")
        print(preview)
        print("\n--- End preview ---\n")
        # Optional: save to a local file for inspection
        with open("output.md", "w", encoding="utf-8") as f:
            f.write(md)
        print("Saved full Markdown to output.md")
    except JinaReaderError as e:
        print(f"Error: {e}")
