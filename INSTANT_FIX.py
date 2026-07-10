#!/usr/bin/env python3
"""
INSTANT FIX - Delete corrupted database and create fresh one
"""
import os
import shutil

print("\n" + "="*70)
print("🔧 INSTANT DATABASE FIX")
print("="*70 + "\n")

# Delete corrupted database
if os.path.exists('database'):
    print("🗑️  Deleting corrupted database...")
    shutil.rmtree('database')
    print("✅ Deleted!\n")

if os.path.exists('__pycache__'):
    print("🗑️  Deleting cache...")
    shutil.rmtree('__pycache__')
    print("✅ Deleted!\n")

print("✅ FIX COMPLETE!")
print("\nNow run: python app.py")
print("The app will create a fresh database automatically.")
print("\n" + "="*70 + "\n")
