import os
import zipfile
import urllib.request
from pathlib import Path


ZIP_URL = "https://github.com/jlowin/fastmcp/archive/refs/heads/main.zip"
ZIP_NAME = "fastmcp-main.zip"


def ensure_zip():
    if not os.path.exists(ZIP_NAME):
        print(f"Downloading {ZIP_URL} -> {ZIP_NAME}")
        urllib.request.urlretrieve(ZIP_URL, ZIP_NAME)
    else:
        print(f"Found existing {ZIP_NAME}, skipping download")


def load_docs_from_zip(zip_path):
    docs = []
    with zipfile.ZipFile(zip_path, "r") as z:
        for name in z.namelist():
            lower = name.lower()
            if lower.endswith(".md") or lower.endswith(".mdx"):
                try:
                    raw = z.read(name)
                    text = raw.decode("utf-8", errors="ignore")
                except Exception:
                    continue
                # remove the first path component
                parts = name.split("/", 1)
                filename = parts[1] if len(parts) > 1 else parts[0]
                docs.append({"filename": filename, "content": text})
    return docs


def build_index(docs):
    try:
        from minsearch import Index
    except Exception as e:
        raise RuntimeError("minsearch not installed. Run 'pip install minsearch' and retry") from e

    index = Index(text_fields=["content"], keyword_fields=["filename"])
    index.fit(docs)
    return index


def search_demo(index, q="demo", top_k=5):
    results = index.search(q)
    # results may be a list of dicts or a dict; normalize
    if results is None:
        return []
    if isinstance(results, dict):
        hits = results.get("results") or results.get("hits") or []
    else:
        hits = results
    # hits items may include 'payload' or be the original doc
    out = []
    for h in hits[:top_k]:
        if isinstance(h, dict):
            if "payload" in h and isinstance(h["payload"], dict):
                payload = h["payload"]
                out.append(payload.get("filename") or payload.get("id"))
            else:
                out.append(h.get("filename") or h.get("id"))
        else:
            out.append(str(h))
    return out


def main():
    ensure_zip()
    docs = load_docs_from_zip(ZIP_NAME)
    print(f"Loaded {len(docs)} .md/.mdx documents from {ZIP_NAME}")
    index = build_index(docs)
    top = search_demo(index, "demo", top_k=5)
    print("Top results for query 'demo':")
    for i, f in enumerate(top, 1):
        print(i, f)
    if top:
        print("\nFirst file returned:", top[0])


if __name__ == "__main__":
    main()
