"""
Ayushvi - Project Cleanup Script
Removes unnecessary and unused files from the project
"""

import os
import shutil
from pathlib import Path

# Files and directories to remove
REMOVE_ITEMS = [
    'ChatGPT.html',
    'ChatGPT_files/',
    'Ayushvi.ipynb - Colab.html',
    'Ayushvi.ipynb - Colab_files/',
    'proj.html',
    'scanner.html',
    'signup.html',
    'moodtracker.html',
    '__pycache__/',
    'plan/',
    'plain/',
    'front/',
    'all-classification-templetes-for-ML-master/',
    'archive (2)/',
    'mood/',
    'imagedataset/',
    'Indian Medicinal Leaves Image Datasets.zip',
    'plant_model.h5/',
    'plant_mood.h5/',
    'blank/',
    '.vscode/',
    '.git/',
    '*.pyc',
    '*.pyo',
    '.DS_Store'
]

KEEP_ITEMS = [
    'train/',  # Training data
    'models/',  # Trained models
    'templates/',  # Flask templates
    'static/',  # Static files
    'uploads/',  # User uploads
    'venv/',  # Virtual environment
]

def cleanup_project():
    """Remove unnecessary files"""
    print("\n" + "="*50)
    print("  🧹 Ayushvi - Project Cleanup")
    print("="*50 + "\n")
    
    removed_count = 0
    
    for item in REMOVE_ITEMS:
        try:
            if item.endswith('/'):
                path = Path(item.rstrip('/'))
                if path.exists():
                    print(f"Removing directory: {item}")
                    shutil.rmtree(path)
                    removed_count += 1
            else:
                # Handle glob patterns
                if '*' in item:
                    for file in Path('.').glob(item):
                        print(f"Removing file: {file}")
                        file.unlink()
                        removed_count += 1
                else:
                    path = Path(item)
                    if path.exists():
                        print(f"Removing file: {item}")
                        path.unlink()
                        removed_count += 1
        except Exception as e:
            print(f"⚠ Could not remove {item}: {e}")
    
    print(f"\n✓ Cleanup complete! Removed {removed_count} items")
    
    print("\n" + "="*50)
    print("  📁 Remaining Structure")
    print("="*50 + "\n")
    
    print("Essential Files:")
    print("  ✓ app.py - Main Flask application")
    print("  ✓ requirements.txt - Python dependencies")
    print("  ✓ train_model.py - Model training script")
    print("  ✓ README.md - Documentation")
    print("  ✓ run.bat / run.sh - Startup scripts")
    
    print("\nDirectories:")
    for item in KEEP_ITEMS:
        path = Path(item.rstrip('/'))
        if path.exists():
            print(f"  ✓ {item}")
    
    print("\n" + "="*50)
    print("  ✓ Project cleaned and organized!")
    print("="*50 + "\n")

if __name__ == '__main__':
    response = input("⚠️  This will delete many files. Continue? (yes/no): ").lower()
    if response == 'yes':
        cleanup_project()
    else:
        print("Cleanup cancelled.")
