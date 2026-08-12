import os
import shutil

def build_public_dir():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    public_dir = os.path.join(base_dir, "public")
    
    if os.path.exists(public_dir):
        shutil.rmtree(public_dir)
    
    os.makedirs(public_dir, exist_ok=True)
    
    # 1. Copy templates/index.html -> public/index.html
    src_html = os.path.join(base_dir, "templates", "index.html")
    dst_html = os.path.join(public_dir, "index.html")
    if os.path.exists(src_html):
        shutil.copy2(src_html, dst_html)
        print(f"✅ Copied {src_html} -> {dst_html}")
    
    # 2. Copy static/ -> public/static/
    src_static = os.path.join(base_dir, "static")
    dst_static = os.path.join(public_dir, "static")
    if os.path.exists(src_static):
        shutil.copytree(src_static, dst_static)
        print(f"✅ Copied {src_static} -> {dst_static}")

if __name__ == "__main__":
    build_public_dir()
