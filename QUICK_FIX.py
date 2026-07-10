#!/usr/bin/env python3
"""
QUICK FIX for "file is not a database" error
Just run: python QUICK_FIX.py
"""
import os
import shutil

print("\n" + "="*60)
print("🔧 QUICK DATABASE FIX")
print("="*60 + "\n")

# Step 1: Check if database folder exists
if os.path.exists('database'):
    print("📁 Found database folder")
    
    # Step 2: Delete it
    print("🗑️  Deleting corrupted database...")
    shutil.rmtree('database')
    print("✅ Corrupted database deleted!")
else:
    print("📁 No database folder found")

# Step 3: Create fresh folder
print("\n📁 Creating fresh database folder...")
os.makedirs('database', exist_ok=True)
print("✅ Fresh database folder created!")

# Step 4: Delete Python cache
if os.path.exists('__pycache__'):
    print("\n🗑️  Deleting Python cache...")
    shutil.rmtree('__pycache__')
    print("✅ Cache deleted!")

print("\n" + "="*60)
print("✅ FIX COMPLETE!")
print("="*60)
print("\nNow run:")
print("  python app.py")
print("\nThe app will create a fresh database automatically.")
print("\n" + "="*60 + "\n")
