#!/usr/bin/env python3
"""
Check and fix measurements in database
"""
import sqlite3
import os

DATABASE = 'database/boutique.db'

if not os.path.exists(DATABASE):
    print("❌ Database not found!")
    print("Run: python RESET_DATABASE.py")
    exit(1)

conn = sqlite3.connect(DATABASE)
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

print("\n" + "="*70)
print("📊 CHECKING MEASUREMENTS DATABASE")
print("="*70 + "\n")

# Check customers
customers = cursor.execute('SELECT * FROM customers').fetchall()
print(f"👥 Total Customers: {len(customers)}")
for c in customers:
    print(f"   • {c['name']} (ID: {c['id']}, Phone: {c['phone']})")

print()

# Check measurements
measurements = cursor.execute('SELECT * FROM measurements').fetchall()
print(f"📏 Total Measurements: {len(measurements)}")

if measurements:
    print("\nMeasurements Details:")
    for m in measurements:
        print(f"\n  📋 Measurement ID: {m['id']}")
        print(f"     Customer ID: {m['customer_id']}")
        print(f"     Customer Name: {m['customer_name']}")
        print(f"     Phone: {m['phone']}")
        print(f"     Dress Type: {m['dress_type']}")
        print(f"     Order ID: {m['order_id']}")
        print(f"     Created: {m['created_at']}")
        
        # Show some measurements
        if m['bust']:
            print(f"     Bust: {m['bust']}\"")
        if m['waist']:
            print(f"     Waist: {m['waist']}\"")
        if m['hip']:
            print(f"     Hip: {m['hip']}\"")
else:
    print("\n   ⚠️  No measurements found in database!")
    print("   Try adding measurements at: http://localhost:5000/measurement")

print("\n" + "="*70)
print("🔧 FIX OPTIONS")
print("="*70 + "\n")

if measurements:
    # Check for measurements with NULL customer_id
    null_customer_ids = [m for m in measurements if m['customer_id'] is None]
    
    if null_customer_ids:
        print(f"⚠️  Found {len(null_customer_ids)} measurements with NULL customer_id")
        print("\n🔧 Fixing measurements...")
        
        for m in null_customer_ids:
            # Try to find customer by phone
            customer = cursor.execute('SELECT id FROM customers WHERE phone = ?', (m['phone'],)).fetchone()
            if customer:
                cursor.execute('UPDATE measurements SET customer_id = ? WHERE id = ?',
                             (customer['id'], m['id']))
                print(f"   ✅ Fixed measurement ID {m['id']} - linked to customer ID {customer['id']}")
            else:
                print(f"   ⚠️  Measurement ID {m['id']} - no matching customer found for phone {m['phone']}")
        
        conn.commit()
        print("\n✅ Database updated!")
    else:
        print("✅ All measurements have customer_id set correctly!")
else:
    print("ℹ️  No measurements to fix")

conn.close()

print("\n" + "="*70)
print("✅ CHECK COMPLETE")
print("="*70 + "\n")
