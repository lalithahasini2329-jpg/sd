#!/usr/bin/env python3
"""
ONE-COMMAND FIX AND RUN
Deletes corrupted database and starts server
"""
import os
import shutil
import subprocess
import sys

print("\n" + "="*60)
print("  SRI DATTA BOUTIQUE - COMPLETE FIX & RUN")
print("="*60 + "\n")

# Step 1: Delete database
print("[1/3] Deleting corrupted database...")
if os.path.exists('database'):
    try:
        shutil.rmtree('database')
        print("✅ Database deleted!\n")
    except Exception as e:
        print(f"⚠️  Error: {e}")
        print("Close any programs using the database and try again.\n")
        input("Press Enter to exit...")
        sys.exit(1)

# Step 2: Delete cache
print("[2/3] Deleting cache...")
if os.path.exists('__pycache__'):
    try:
        shutil.rmtree('__pycache__')
        print("✅ Cache deleted!\n")
    except:
        pass

# Step 3: Start server
print("[3/3] Starting server (will create fresh database)...")
print("="*60 + "\n")

try:
    subprocess.run([sys.executable, 'app.py'])
except KeyboardInterrupt:
    print("\n\n✅ Server stopped.")
except Exception as e:
    print(f"\n⚠️  Error: {e}")
    print("\nTry running manually: python app.py")
    input("\nPress Enter to exit...")
