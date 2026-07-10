#!/usr/bin/env python3
"""
COMPLETE DATABASE RESET
Deletes old database and creates fresh one with correct schema
"""
import os
import shutil
import sqlite3

print("\n" + "="*70)
print("🔧 COMPLETE DATABASE RESET")
print("="*70 + "\n")

# Step 1: Delete old database
if os.path.exists('database'):
    print("🗑️  Deleting old database folder...")
    shutil.rmtree('database')
    print("✅ Old database deleted!")
else:
    print("📁 No existing database found")

# Step 2: Delete cache
if os.path.exists('__pycache__'):
    print("🗑️  Deleting Python cache...")
    shutil.rmtree('__pycache__')
    print("✅ Cache deleted!")

# Step 3: Create fresh database
print("\n📁 Creating fresh database folder...")
os.makedirs('database', exist_ok=True)

DATABASE = 'database/boutique.db'
conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

print("📊 Creating database tables...\n")

# Appointments
cursor.execute('''CREATE TABLE appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    phone TEXT NOT NULL,
    email TEXT,
    service TEXT NOT NULL,
    appointment_date DATE NOT NULL,
    appointment_time TEXT NOT NULL,
    status TEXT DEFAULT 'pending',
    message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)''')
print("  ✅ appointments")

# Customers
cursor.execute('''CREATE TABLE customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT UNIQUE NOT NULL,
    email TEXT,
    password TEXT,
    address TEXT,
    city TEXT,
    pincode TEXT,
    delivery_method TEXT DEFAULT 'home',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)''')
print("  ✅ customers")

# Measurements (ALL 38 fields)
cursor.execute('''CREATE TABLE measurements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER,
    customer_name TEXT NOT NULL,
    phone TEXT NOT NULL,
    order_id TEXT,
    dress_type TEXT NOT NULL,
    
    bust REAL, upper_bust REAL, under_bust REAL, waist REAL,
    shoulder_width REAL, across_front REAL, across_back REAL,
    armhole REAL, sleeve_length REAL, sleeve_round REAL,
    elbow_round REAL, wrist_round REAL,
    
    neck_round REAL, front_neck_depth REAL, back_neck_depth REAL,
    collar_size REAL,
    
    hip REAL, waist_to_hip REAL, thigh_round REAL,
    knee_length REAL, calf_round REAL, ankle_round REAL,
    
    dress_length REAL, top_length REAL, blouse_length REAL,
    skirt_length REAL, lehenga_length REAL, kurti_length REAL,
    
    slit_length REAL, flare REAL, margin REAL, lining_length REAL,
    
    notes TEXT,
    design_image TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers (id)
)''')
print("  ✅ measurements (38 fields)")

# Orders
cursor.execute('''CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    service TEXT NOT NULL,
    status TEXT DEFAULT 'measurement',
    measurement_done BOOLEAN DEFAULT 0,
    cutting_done BOOLEAN DEFAULT 0,
    stitching_done BOOLEAN DEFAULT 0,
    trial_done BOOLEAN DEFAULT 0,
    ready BOOLEAN DEFAULT 0,
    estimated_cost REAL,
    delivery_date DATE,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers (id)
)''')
print("  ✅ orders")

# Testimonials
cursor.execute('''CREATE TABLE testimonials (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    rating INTEGER NOT NULL,
    review TEXT NOT NULL,
    service TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)''')
print("  ✅ testimonials")

# Contact messages
cursor.execute('''CREATE TABLE contact_messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    email TEXT,
    message TEXT NOT NULL,
    status TEXT DEFAULT 'unread',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)''')
print("  ✅ contact_messages")

# Add sample testimonials
print("\n📝 Adding sample testimonials...")
testimonials = [
    ('Priya Sharma', 5, 'Absolutely stunning work! The designer blouse was perfect. Highly recommend!', 'Designer Blouse'),
    ('Ananya Reddy', 5, 'Best boutique in Hyderabad! My bridal lehenga was a dream come true.', 'Bridal Lehenga'),
    ('Meera Kumar', 5, 'Quick saree fall & pico service and perfect finishing. My go-to place!', 'Saree Fall & Pico')
]
cursor.executemany('INSERT INTO testimonials (customer_name, rating, review, service) VALUES (?, ?, ?, ?)', testimonials)
print("  ✅ Added 3 sample testimonials")

conn.commit()
conn.close()

print("\n" + "="*70)
print("✅ DATABASE RESET COMPLETE!")
print("="*70)
print("\nDatabase created with:")
print("  • appointments table")
print("  • customers table (with address & delivery)")
print("  • measurements table (38 measurement fields!)")
print("  • orders table")
print("  • testimonials table (with 3 samples)")
print("  • contact_messages table")
print("\n🚀 Now run: python app.py")
print("\n" + "="*70 + "\n")
