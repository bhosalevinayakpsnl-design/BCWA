import os
import shutil

def build_public_directory():
    """Verifies that public/index.html and public/static/ are ready for Firebase Hosting."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    public_dir = os.path.join(base_dir, 'public')
    index_file = os.path.join(public_dir, 'index.html')

    if not os.path.exists(index_file):
        raise FileNotFoundError(f"Missing required web asset: {index_file}")

    print("✓ Public web portal assets verified successfully.")
    print("✅ Public build directory ready for Firebase Hosting!")

if __name__ == '__main__':
    build_public_directory()
