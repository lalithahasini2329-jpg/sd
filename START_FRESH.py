#!/usr/bin/env python3
"""
Complete fresh start - delete database and start server
"""
import os
import shutil
import subprocess
import sys

print("\n" + "="*70)
print("🚀 FRESH START")
print("="*70 + "\n")

# Step 1: Delete database
if os.path.exists('database'):
    print("🗑️  Deleting old database...")
    try:
        shutil.rmtree('database')
        print("✅ Database deleted!\n")
    except Exception as e:
        print(f"⚠️  Error: {e}")
        print("Please close any programs using the database and try again.\n")
        sys.exit(1)

# Step 2: Delete cache
if os.path.exists('__pycache__'):
    print("🗑️  Deleting cache...")
    try:
        shutil.rmtree('__pycache__')
        print("✅ Cache deleted!\n")
    except:
        pass

print("✅ READY TO START!")
print("\nStarting server...")
print("="*70 + "\n")

# Step 3: Start server
try:
    subprocess.run([sys.executable, 'app.py'])
except KeyboardInterrupt:
    print("\n\nServer stopped.")
except Exception as e:
    print(f"\nError starting server: {e}")
    print("\nPlease run manually: python app.py")
