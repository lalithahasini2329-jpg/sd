"""
Database Migration Script
Run this to fix database schema issues
"""
import sqlite3
import os

DATABASE = 'database/boutique.db'

def fix_database():
    # Backup old database if exists
    if os.path.exists(DATABASE):
        print("Backing up old database...")
        os.rename(DATABASE, 'database/boutique_old.db')
        print("✓ Old database backed up to boutique_old.db")
    
    # Create fresh database
    os.makedirs('database', exist_ok=True)
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    print("Creating fresh database with correct schema...")
    
    # Appointments table
    cursor.execute('''CREATE TABLE IF NOT EXISTS appointments (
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
    
    # Customers table (updated with new fields)
    cursor.execute('''CREATE TABLE IF NOT EXISTS customers (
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
    
    # Measurements table (updated with all dress types)
    cursor.execute('''CREATE TABLE IF NOT EXISTS measurements (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        customer_name TEXT NOT NULL,
        phone TEXT NOT NULL,
        order_id TEXT,
        dress_type TEXT NOT NULL,
        
        -- Upper Body Measurements
        bust REAL, upper_bust REAL, under_bust REAL, waist REAL,
        shoulder_width REAL, across_front REAL, across_back REAL,
        armhole REAL, sleeve_length REAL, sleeve_round REAL,
        elbow_round REAL, wrist_round REAL,
        
        -- Neck & Design Measurements
        neck_round REAL, front_neck_depth REAL, back_neck_depth REAL,
        collar_size REAL,
        
        -- Lower Body Measurements
        hip REAL, waist_to_hip REAL, thigh_round REAL,
        knee_length REAL, calf_round REAL, ankle_round REAL,
        
        -- Full Length Measurements
        dress_length REAL, top_length REAL, blouse_length REAL,
        skirt_length REAL, lehenga_length REAL, kurti_length REAL,
        
        -- Additional Custom Measurements
        slit_length REAL, flare REAL, margin REAL, lining_length REAL,
        
        notes TEXT,
        design_image TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (customer_id) REFERENCES customers (id)
    )''')
    
    # Orders table
    cursor.execute('''CREATE TABLE IF NOT EXISTS orders (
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
    
    # Testimonials table
    cursor.execute('''CREATE TABLE IF NOT EXISTS testimonials (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_name TEXT NOT NULL,
        rating INTEGER NOT NULL,
        review TEXT NOT NULL,
        service TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Contact messages table
    cursor.execute('''CREATE TABLE IF NOT EXISTS contact_messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT NOT NULL,
        email TEXT,
        message TEXT NOT NULL,
        status TEXT DEFAULT 'unread',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Insert sample testimonials
    print("Adding sample testimonials...")
    cursor.execute("SELECT COUNT(*) FROM testimonials")
    if cursor.fetchone()[0] == 0:
        sample = [
            ('Priya Sharma', 5, 'Absolutely stunning work! The designer blouse was perfect. Highly recommend!', 'Designer Blouse'),
            ('Ananya Reddy', 5, 'Best boutique in Hyderabad! My bridal lehenga was a dream come true.', 'Bridal Lehenga'),
            ('Meera Kumar', 5, 'Quick saree fall & pico service and perfect finishing. My go-to place!', 'Saree Fall & Pico')
        ]
        cursor.executemany("INSERT INTO testimonials (customer_name, rating, review, service) VALUES (?, ?, ?, ?)", sample)
    
    conn.commit()
    conn.close()
    
    print("\n✅ Database fixed successfully!")
    print("\nNew tables created:")
    print("  • appointments")
    print("  • customers (with address & delivery fields)")
    print("  • measurements (with all dress types)")
    print("  • orders")
    print("  • testimonials")
    print("  • contact_messages")
    print("\nYou can now run: python app.py")

if __name__ == '__main__':
    fix_database()
