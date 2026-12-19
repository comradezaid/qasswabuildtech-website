#!/usr/bin/env python3
"""Copy the built site into the GitHub Pages repository.

Run after build.py:
    python3 build.py && python3 publish_github.py /path/to/qasswabuildtech-website

Layout in the repository:
    docs/      the published website (GitHub Pages serves this folder)
    source/    the generator (build.py, blog_posts.py, this script)
"""
import os, shutil, sys, html

SITE_DIR = "/home/user/qasswa-website"
SRC_DIR = os.path.dirname(os.path.abspath(__file__))
DOMAIN = "qasswabuildtech.com"

repo = sys.argv[1] if len(sys.argv) > 1 else "/home/user/qasswabuildtech-website"
docs = os.path.join(repo, "docs")

# 1. Fresh copy of the website into docs/
if os.path.isdir(docs):
    shutil.rmtree(docs)
shutil.copytree(SITE_DIR, docs, ignore=shutil.ignore_patterns(".htaccess", "_redirects", "_headers"))

# 2. GitHub Pages extras: custom domain and no Jekyll processing
open(os.path.join(docs, "CNAME"), "w").write(DOMAIN + "\n")
open(os.path.join(docs, ".nojekyll"), "w").write("")

# 3. GitHub Pages has no server redirects, so old addresses get small forwarding pages
STUB = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Moved | Qasswa Buildtech</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="https://{domain}{to}">
<meta http-equiv="refresh" content="0; url={to}">
<script>location.replace({to_js});</script>
</head><body><p>This page has moved to <a href="{to}">{to}</a>.</p></body></html>
"""
made = 0
for line in open(os.path.join(SITE_DIR, "_redirects")).read().splitlines():
    parts = line.split()
    if len(parts) < 3 or parts[2] != "301":
        continue
    src, dst = parts[0], parts[1]
    if "*" in src:
        continue
    if src.endswith(".pdf"):
        # old brochure links: serve the same file at the old address
        dst_file = os.path.join(docs, dst.lstrip("/"))
        if os.path.exists(dst_file):
            out = os.path.join(docs, src.lstrip("/"))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            shutil.copyfile(dst_file, out)
            made += 1
        continue
    path = src.strip("/")
    if not path:
        continue
    target = os.path.join(docs, path, "index.html")
    if os.path.exists(target):
        continue
    os.makedirs(os.path.dirname(target), exist_ok=True)
    open(target, "w").write(STUB.format(domain=DOMAIN, to=html.escape(dst), to_js=repr(dst)))
    made += 1

# 4. Keep the generator in the repository too
src_out = os.path.join(repo, "source")
os.makedirs(src_out, exist_ok=True)
for f in ("build.py", "blog_posts.py", "publish_github.py"):
    shutil.copyfile(os.path.join(SRC_DIR, f), os.path.join(src_out, f))

print(f"docs/ updated, {made} forwarding pages, source/ updated")
