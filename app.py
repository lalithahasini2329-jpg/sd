"""
SRI DATTA DESIGNER BOUTIQUE - Complete Website
Owner: Prathipati Sri Durga Sravanthi
Location: Kukatpally, Hyderabad, Telangana
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash, send_from_directory
from flask_cors import CORS
from datetime import datetime, timedelta
import json
import os
import sqlite3
from functools import wraps

app = Flask(__name__)
app.secret_key = 'sri-datta-boutique-2025-secret'
CORS(app)

DATABASE = 'database/boutique.db'

# Real Boutique Information
BOUTIQUE_INFO = {
    'name': 'Sri Datta Designer Boutique',
    'address': 'Near by Srinivasa Nilayam, Aleap Circle, Kakatiya Hills, Kukatpally, Hyderabad, Telangana',
    'phone': '7997442224',
    'whatsapp': '6305709623',
    'email': 'sravshasini2004@gmail.com',
    'instagram': '@sridatta_boutique',
    'working_hours': 'Mon-Sat: 10:00 AM - 9:00 PM, Sun: 10:00 AM - 2:00 PM',
    'founder': 'Prathipati Sri Durga Sravanthi',
    'experience': '7 years',
    'tagline': 'Design Your Dreams, Wear Your Story'
}

# Updated Service List
SERVICES = [
    {
        'id': 'bridal-stitching',
        'name': 'Bridal Stitching',
        'price': '₹15,000+',
        'time': '15-20 days',
        'description': 'Complete bridal outfit stitching with intricate embroidery and perfect finishing for your special day.',
        'features': ['Custom Design', 'Premium Fabrics', 'Hand Embroidery', 'Perfect Fit']
    },
    {
        'id': 'bridal-blouse',
        'name': 'Bridal Blouse Stitching',
        'price': '₹2,000+',
        'time': '7-10 days',
        'description': 'Exquisite bridal blouses with heavy work, designer patterns, and customized embellishments.',
        'features': ['Heavy Work', 'Designer Patterns', 'Custom Embellishments', 'Perfect Fit']
    },
    {
        'id': 'designer-blouse',
        'name': 'Designer Blouse Stitching',
        'price': '₹700-1,500',
        'time': '4-5 days',
        'description': 'Trendy designer blouses with contemporary patterns and modern designs.',
        'features': ['Modern Designs', 'Various Neck Patterns', 'Quality Stitching', 'Custom Fitting']
    },
    {
        'id': 'lehenga',
        'name': 'Lehenga Stitching',
        'price': '₹10,000+',
        'time': '10-15 days',
        'description': 'Beautiful lehengas for weddings, parties, and special occasions with custom designs.',
        'features': ['Custom Design', 'Premium Fabrics', 'Designer Work', 'Perfect Draping']
    },
    {
        'id': 'long-frock',
        'name': 'Long Frock Stitching',
        'price': '₹3,000-5,000',
        'time': '6-8 days',
        'description': 'Elegant long frocks for parties and special events with modern styling.',
        'features': ['Contemporary Style', 'Comfortable Fit', 'Quality Fabric', 'Designer Patterns']
    },
    {
        'id': 'anarkali',
        'name': 'Anarkali Stitching',
        'price': '₹4,000-6,000',
        'time': '7-10 days',
        'description': 'Traditional Anarkali suits with modern touch for weddings and festivities.',
        'features': ['Traditional Style', 'Modern Touch', 'Flowy Design', 'Custom Embroidery']
    },
    {
        'id': 'salwar-suit',
        'name': 'Salwar Suit Stitching',
        'price': '₹1,500-3,000',
        'time': '5-7 days',
        'description': 'Comfortable and stylish salwar suits for everyday wear and casual occasions.',
        'features': ['Comfortable Fit', 'Various Styles', 'Quality Stitching', 'Affordable']
    },
    {
        'id': 'churidar',
        'name': 'Churidar Stitching',
        'price': '₹1,200-2,500',
        'time': '4-6 days',
        'description': 'Classic churidar suits with perfect fitting and elegant designs.',
        'features': ['Perfect Fit', 'Classic Style', 'Quality Work', 'Various Patterns']
    },
    {
        'id': 'kids-wear',
        'name': 'Kids Wear Stitching',
        'price': '₹1,500-3,000',
        'time': '5-7 days',
        'description': 'Adorable outfits for kids - birthday specials, traditional wear, and party outfits.',
        'features': ['Cute Designs', 'Comfortable Fabric', 'Birthday Specials', 'Traditional & Western']
    },
    {
        'id': 'party-wear',
        'name': 'Party Wear Stitching',
        'price': '₹3,500-7,000',
        'time': '7-10 days',
        'description': 'Glamorous party wear outfits with designer embellishments and modern styling.',
        'features': ['Designer Work', 'Modern Styling', 'Premium Fabrics', 'Stand Out Look']
    },
    {
        'id': 'saree-fall-pico',
        'name': 'Saree Fall & Pico',
        'price': '₹300-600',
        'time': '2-3 days',
        'description': 'Professional saree fall and pico work with neat finishing and quality stitching.',
        'features': ['Quick Service', 'Neat Finishing', 'Quality Thread', 'Same Day Available']
    }
]

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    os.makedirs('database', exist_ok=True)
    conn = get_db()
    cursor = conn.cursor()
    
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
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS testimonials (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_name TEXT NOT NULL,
        rating INTEGER NOT NULL,
        review TEXT NOT NULL,
        service TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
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

with app.app_context():
    init_db()

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'customer_id' not in session:
            flash('Please login to access this page', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'admin' not in session:
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated

# ============= ROUTES =============

@app.route('/')
def index():
    conn = get_db()
    testimonials = conn.execute('SELECT * FROM testimonials ORDER BY created_at DESC LIMIT 3').fetchall()
    conn.close()
    return render_template('index.html', 
                         boutique=BOUTIQUE_INFO, 
                         services=SERVICES[:4],
                         testimonials=testimonials)

@app.route('/about')
def about():
    return render_template('about.html', boutique=BOUTIQUE_INFO)

@app.route('/services')
def services():
    return render_template('services.html', services=SERVICES, boutique=BOUTIQUE_INFO)

@app.route('/mangam-work')
def mangam_work():
    # Mangam work gallery items - Real maggam work photos
    mangam_items = [
        {'id': 1, 'title': 'Red Bridal Blouse - Stone & Bead Work', 'image': 'maggam1.jpg', 'category': 'bridal', 'description': 'Exquisite stone and bead work on red bridal blouse'},
        {'id': 2, 'title': 'Designer Red Blouse - Intricate Patterns', 'image': 'maggam2.jpg', 'category': 'bridal', 'description': 'Heavy stone work with detailed patterns'},
        {'id': 3, 'title': 'Pink Party Wear Blouse - Floral Design', 'image': 'maggam3.jpg', 'category': 'party', 'description': 'Beautiful floral embroidery with sequins'},
        {'id': 4, 'title': 'Green Designer Blouse - Traditional Work', 'image': 'maggam4.jpg', 'category': 'designer', 'description': 'Traditional maggam work with gold thread'},
        {'id': 5, 'title': 'Purple Bridal Blouse - Premium Work', 'image': 'maggam5.jpg', 'category': 'bridal', 'description': 'Premium bridal work with heavy embellishments'},
        {'id': 6, 'title': 'Blue Party Wear - Stone & Sequin Mix', 'image': 'maggam6.jpg', 'category': 'party', 'description': 'Stunning mix of stones and sequins'},
    ]
    return render_template('mangam_work.html', items=mangam_items, boutique=BOUTIQUE_INFO)

@app.route('/gallery')
def gallery():
    category = request.args.get('category', 'all')
    designs = [
        {'id': 1, 'title': 'Lehenga', 'category': 'lehenga', 'image': 'design1.jpg', 'price': '₹10,000+'},
        {'id': 2, 'title': 'Lehenga', 'category': 'lehenga', 'image': 'design2.jpg', 'price': '₹15,000+'},
        {'id': 3, 'title': 'Lehenga ', 'category': 'lehenga', 'image': 'design3.jpg', 'price': 'Visit Us'},
        {'id': 4, 'title': 'Long Frocks', 'category': 'Frocks', 'image': 'design4.jpg', 'price': '₹10,000+'},
        {'id': 5, 'title': 'Long Frocks', 'category': 'Frocks', 'image': 'design5.jpg', 'price': '₹15,000+'},
        {'id': 6, 'title': 'Long Frocks', 'category': 'Frocks', 'image': 'design6.jpg', 'price': 'Visit Us'},
        {'id': 7, 'title': 'Anarkali', 'category': 'Anarkali', 'image': 'design7.jpg', 'price': '₹10,000+'},
        {'id': 8, 'title': 'Anarkali', 'category': 'Anarkali', 'image': 'design8.jpg', 'price': '₹15,000+'},
        {'id': 9, 'title': 'Anarkali', 'category': 'Anarkali', 'image': 'design9.jpg', 'price': 'Visit Us'},
        {'id': 10, 'title': 'Half Saree', 'category': 'Half Saree', 'image': 'design10.jpg', 'price': '₹10,000+'},
        {'id': 11, 'title': 'Half Saree', 'category': 'Half Saree', 'image': 'design11.jpg', 'price': '₹15,000+'},
        {'id': 12, 'title': 'Half Saree', 'category': 'Half Saree', 'image': 'design12.jpg', 'price': 'Visit Us'},
        {'id': 13, 'title': 'Kids Wear', 'category': 'Kids Wear', 'image': 'design13.jpg', 'price': '₹10,000+'},
        {'id': 14, 'title': 'Kids Wear', 'category': 'Kids Wear', 'image': 'design14.jpg', 'price': '₹15,000+'},
        {'id': 15, 'title': 'Kids Wear', 'category': 'Kids Wear', 'image': 'design15.jpg', 'price': 'Visit Us'},
    ]
    return render_template('gallery.html', designs=designs, category=category, boutique=BOUTIQUE_INFO)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        phone = request.form.get('phone')
        email = request.form.get('email', '')
        service = request.form.get('service')
        date = request.form.get('date')
        time = request.form.get('time')
        message = request.form.get('message', '')
        
        conn = get_db()
        
        # If service, date, and time are provided, it's a booking
        if service and date and time:
            # Save to appointments table
            conn.execute('''INSERT INTO appointments (customer_name, phone, email, service, appointment_date, appointment_time, message, status)
                           VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                        (name, phone, email, service, date, time, message, 'pending'))
            conn.commit()
            conn.close()
            
            flash('🎉 Appointment booked successfully! We will call you within 24 hours to confirm your booking.', 'success')
            return redirect(url_for('contact'))
        else:
            # Save to contact messages table
            conn.execute('''INSERT INTO contact_messages (name, phone, email, message, status)
                           VALUES (?, ?, ?, ?, ?)''',
                        (name, phone, email, message, 'unread'))
            conn.commit()
            conn.close()
            
            flash('Thank you! Your message has been sent. We will contact you soon.', 'success')
            return redirect(url_for('contact'))
    
    return render_template('contact.html', boutique=BOUTIQUE_INFO, services=SERVICES)

@app.route('/faq')
def faq():
    faqs = [
        {'q': 'How long does bridal blouse stitching take?', 'a': 'Typically 7-10 days for bridal blouse with heavy work.'},
        {'q': 'Do you provide home delivery?', 'a': 'Yes! Free delivery within 5km radius from Kukatpally.'},
        {'q': 'Can I bring my own fabric?', 'a': 'Absolutely! You can bring your own fabric and we\'ll create the perfect design.'},
        {'q': 'What is your cancellation policy?', 'a': 'Cancellations accepted 24 hours before appointment. After measurement, 50% cost applies.'},
        {'q': 'Do you offer same-day service?', 'a': 'Yes, for saree fall & pico work, same-day service is available.'}
    ]
    return render_template('faq.html', faqs=faqs, boutique=BOUTIQUE_INFO)

@app.route('/privacy')
def privacy():
    return render_template('privacy.html', boutique=BOUTIQUE_INFO)

@app.route('/terms')
def terms():
    return render_template('terms.html', boutique=BOUTIQUE_INFO)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        phone = request.form.get('phone', '').strip()
        password = request.form.get('password', '')
        
        # Hash the provided password
        import hashlib
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        conn = get_db()
        customer = conn.execute('SELECT * FROM customers WHERE phone = ? AND password = ?', 
                               (phone, hashed_password)).fetchone()
        conn.close()
        
        if customer:
            session['customer_id'] = customer['id']
            session['customer_name'] = customer['name']
            flash('✅ Welcome back!', 'success')
            return redirect(url_for('customer_dashboard'))
        
        flash('Invalid phone number or password', 'error')
    return render_template('login.html', boutique=BOUTIQUE_INFO)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        address = request.form.get('address', '').strip()
        city = request.form.get('city', '').strip()
        pincode = request.form.get('pincode', '').strip()
        
        # Validation
        if not name or len(name) < 2:
            flash('Please enter a valid name', 'error')
            return render_template('register.html', boutique=BOUTIQUE_INFO)
        
        if not phone or len(phone) != 10 or not phone.isdigit():
            flash('Please enter a valid 10-digit phone number', 'error')
            return render_template('register.html', boutique=BOUTIQUE_INFO)
        
        if email and '@' not in email:
            flash('Please enter a valid email address', 'error')
            return render_template('register.html', boutique=BOUTIQUE_INFO)
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long', 'error')
            return render_template('register.html', boutique=BOUTIQUE_INFO)
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return render_template('register.html', boutique=BOUTIQUE_INFO)
        
        # Hash password (simple hashing - in production use bcrypt or argon2)
        import hashlib
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        conn = get_db()
        try:
            # Check if phone already exists
            existing = conn.execute('SELECT id FROM customers WHERE phone = ?', (phone,)).fetchone()
            if existing:
                flash('Phone number already registered. Please login instead.', 'error')
                conn.close()
                return render_template('register.html', boutique=BOUTIQUE_INFO)
            
            # Check if email already exists (if provided)
            if email:
                existing_email = conn.execute('SELECT id FROM customers WHERE email = ?', (email,)).fetchone()
                if existing_email:
                    flash('Email address already registered. Please use a different email.', 'error')
                    conn.close()
                    return render_template('register.html', boutique=BOUTIQUE_INFO)
            
            # Insert new customer
            conn.execute('''INSERT INTO customers 
                           (name, phone, email, password, address, city, pincode) 
                           VALUES (?, ?, ?, ?, ?, ?, ?)''',
                        (name, phone, email or None, hashed_password, address or None, city or None, pincode or None))
            conn.commit()
            
            flash('✅ Registration successful! Please login to continue.', 'success')
            conn.close()
            return redirect(url_for('login'))
        except Exception as e:
            print(f"Registration error: {e}")
            flash('Registration failed. Please try again.', 'error')
            conn.close()
    
    return render_template('register.html', boutique=BOUTIQUE_INFO)

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('index'))

# Book appointment route removed - users contact directly via contact page

@app.route('/measurement', methods=['GET', 'POST'])
@login_required
def measurement():
    if request.method == 'POST':
        # Customer details
        customer_name = request.form.get('customer_name')
        phone = request.form.get('phone')
        order_id = request.form.get('order_id', '')
        dress_type = request.form.get('dress_type')
        notes = request.form.get('notes', '')
        
        # Upper Body Measurements
        bust = request.form.get('bust')
        upper_bust = request.form.get('upper_bust')
        under_bust = request.form.get('under_bust')
        waist = request.form.get('waist')
        shoulder_width = request.form.get('shoulder_width')
        across_front = request.form.get('across_front')
        across_back = request.form.get('across_back')
        armhole = request.form.get('armhole')
        sleeve_length = request.form.get('sleeve_length')
        sleeve_round = request.form.get('sleeve_round')
        elbow_round = request.form.get('elbow_round')
        wrist_round = request.form.get('wrist_round')
        
        # Neck & Design Measurements
        neck_round = request.form.get('neck_round')
        front_neck_depth = request.form.get('front_neck_depth')
        back_neck_depth = request.form.get('back_neck_depth')
        collar_size = request.form.get('collar_size')
        
        # Lower Body Measurements
        hip = request.form.get('hip')
        waist_to_hip = request.form.get('waist_to_hip')
        thigh_round = request.form.get('thigh_round')
        knee_length = request.form.get('knee_length')
        calf_round = request.form.get('calf_round')
        ankle_round = request.form.get('ankle_round')
        
        # Full Length Measurements
        dress_length = request.form.get('dress_length')
        top_length = request.form.get('top_length')
        blouse_length = request.form.get('blouse_length')
        skirt_length = request.form.get('skirt_length')
        lehenga_length = request.form.get('lehenga_length')
        kurti_length = request.form.get('kurti_length')
        
        # Additional Custom Measurements
        slit_length = request.form.get('slit_length')
        flare = request.form.get('flare')
        margin = request.form.get('margin')
        lining_length = request.form.get('lining_length')
        
        # Handle file upload
        design_image = None
        if 'design_image' in request.files:
            file = request.files['design_image']
            if file and file.filename:
                design_image = file.filename
        
        conn = get_db()
        conn.execute('''INSERT INTO measurements 
                       (customer_id, customer_name, phone, order_id, dress_type,
                        bust, upper_bust, under_bust, waist, shoulder_width, across_front, across_back,
                        armhole, sleeve_length, sleeve_round, elbow_round, wrist_round,
                        neck_round, front_neck_depth, back_neck_depth, collar_size,
                        hip, waist_to_hip, thigh_round, knee_length, calf_round, ankle_round,
                        dress_length, top_length, blouse_length, skirt_length, lehenga_length, kurti_length,
                        slit_length, flare, margin, lining_length,
                        notes, design_image)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                    (session.get('customer_id'), customer_name, phone, order_id, dress_type,
                     bust, upper_bust, under_bust, waist, shoulder_width, across_front, across_back,
                     armhole, sleeve_length, sleeve_round, elbow_round, wrist_round,
                     neck_round, front_neck_depth, back_neck_depth, collar_size,
                     hip, waist_to_hip, thigh_round, knee_length, calf_round, ankle_round,
                     dress_length, top_length, blouse_length, skirt_length, lehenga_length, kurti_length,
                     slit_length, flare, margin, lining_length,
                     notes, design_image))
        conn.commit()
        conn.close()
        
        flash('✓ All measurements saved successfully! Our tailor will review for perfect fitting.', 'success')
        return redirect(url_for('customer_dashboard'))
    
    return render_template('measurement.html', boutique=BOUTIQUE_INFO)

@app.route('/customer/dashboard')
@login_required
def customer_dashboard():
    conn = get_db()
    customer = conn.execute('SELECT * FROM customers WHERE id = ?', (session['customer_id'],)).fetchone()
    orders = conn.execute('SELECT * FROM orders WHERE customer_id = ? ORDER BY created_at DESC', 
                         (session['customer_id'],)).fetchall()
    
    # Fetch measurements by customer_id OR phone number (for backward compatibility)
    measurements = conn.execute('''SELECT * FROM measurements 
                                  WHERE customer_id = ? OR phone = ? 
                                  ORDER BY created_at DESC''',
                               (session['customer_id'], customer['phone'])).fetchall()
    
    appointments = conn.execute('SELECT * FROM appointments WHERE phone = ? ORDER BY created_at DESC LIMIT 10',
                               (customer['phone'],)).fetchall()
    conn.close()
    return render_template('customer_dashboard.html', 
                         customer=customer,
                         orders=orders, 
                         measurements=measurements,
                         appointments=appointments,
                         boutique=BOUTIQUE_INFO)

@app.route('/order-status/<int:order_id>')
@login_required
def order_status(order_id):
    conn = get_db()
    order = conn.execute('SELECT * FROM orders WHERE id = ? AND customer_id = ?', 
                        (order_id, session['customer_id'])).fetchone()
    conn.close()
    if not order:
        flash('Order not found', 'error')
        return redirect(url_for('customer_dashboard'))
    return render_template('order_status.html', order=order, boutique=BOUTIQUE_INFO)

@app.route('/update-profile', methods=['POST'])
@login_required
def update_profile():
    name = request.form.get('name')
    email = request.form.get('email', '')
    address = request.form.get('address', '')
    
    conn = get_db()
    conn.execute('UPDATE customers SET name = ?, email = ?, address = ? WHERE id = ?',
                (name, email, address, session['customer_id']))
    conn.commit()
    conn.close()
    
    session['customer_name'] = name
    flash('✓ Profile updated successfully!', 'success')
    return redirect(url_for('customer_dashboard'))

@app.route('/update-delivery-settings', methods=['POST'])
@login_required
def update_delivery_settings():
    delivery_method = request.form.get('delivery_method')
    delivery_address = request.form.get('delivery_address', '')
    city = request.form.get('city', 'Hyderabad')
    pincode = request.form.get('pincode', '')
    
    conn = get_db()
    
    if delivery_method == 'home':
        # For home delivery, save address
        conn.execute('''UPDATE customers 
                       SET delivery_method = ?, address = ?, city = ?, pincode = ? 
                       WHERE id = ?''',
                    (delivery_method, delivery_address, city, pincode, session['customer_id']))
    else:
        # For store pickup, just save method
        conn.execute('UPDATE customers SET delivery_method = ? WHERE id = ?',
                    (delivery_method, session['customer_id']))
    
    conn.commit()
    conn.close()
    
    flash('✓ Delivery settings saved successfully!', 'success')
    return redirect(url_for('customer_dashboard'))

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        if request.form.get('username') == 'admin' and request.form.get('password') == 'sridatta2025':
            session['admin'] = True
            return redirect(url_for('admin_dashboard'))
        flash('Invalid credentials', 'error')
    return render_template('admin_login.html')

@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    conn = get_db()
    stats = {
        'appointments': conn.execute('SELECT COUNT(*) FROM appointments').fetchone()[0],
        'pending': conn.execute('SELECT COUNT(*) FROM appointments WHERE status="pending"').fetchone()[0],
        'customers': conn.execute('SELECT COUNT(*) FROM customers').fetchone()[0],
        'orders': conn.execute('SELECT COUNT(*) FROM orders').fetchone()[0],
        'messages': conn.execute('SELECT COUNT(*) FROM contact_messages').fetchone()[0],
        'unread_messages': conn.execute('SELECT COUNT(*) FROM contact_messages WHERE status="unread"').fetchone()[0],
        'measurements': conn.execute('SELECT COUNT(*) FROM measurements').fetchone()[0]
    }
    recent = conn.execute('SELECT * FROM appointments ORDER BY created_at DESC LIMIT 10').fetchall()
    messages = conn.execute('SELECT * FROM contact_messages ORDER BY created_at DESC LIMIT 10').fetchall()
    conn.close()
    return render_template('admin_dashboard.html', stats=stats, appointments=recent, messages=messages, boutique=BOUTIQUE_INFO)

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect(url_for('index'))

@app.route('/admin/measurements')
@admin_required
def admin_measurements():
    conn = get_db()
    measurements = conn.execute('SELECT * FROM measurements ORDER BY created_at DESC').fetchall()
    conn.close()
    return render_template('admin_measurements.html', measurements=measurements, boutique=BOUTIQUE_INFO)

@app.route('/api/update-appointment-status/<int:appointment_id>', methods=['POST'])
@admin_required
def update_appointment_status(appointment_id):
    data = request.get_json()
    new_status = data.get('status')
    
    conn = get_db()
    conn.execute('UPDATE appointments SET status = ? WHERE id = ?', (new_status, appointment_id))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'message': 'Status updated'})

@app.route('/api/mark-message-read/<int:message_id>', methods=['POST'])
@admin_required
def mark_message_read(message_id):
    conn = get_db()
    conn.execute('UPDATE contact_messages SET status = "read" WHERE id = ?', (message_id,))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'message': 'Message marked as read'})

# Admin Delete Routes
@app.route('/api/delete-appointment/<int:appointment_id>', methods=['DELETE'])
@admin_required
def delete_appointment(appointment_id):
    conn = get_db()
    conn.execute('DELETE FROM appointments WHERE id = ?', (appointment_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True, 'message': 'Appointment deleted'})

@app.route('/api/delete-message/<int:message_id>', methods=['DELETE'])
@admin_required
def delete_message(message_id):
    conn = get_db()
    conn.execute('DELETE FROM contact_messages WHERE id = ?', (message_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True, 'message': 'Message deleted'})

@app.route('/api/delete-measurement/<int:measurement_id>', methods=['DELETE'])
@admin_required
def delete_measurement(measurement_id):
    conn = get_db()
    conn.execute('DELETE FROM measurements WHERE id = ?', (measurement_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True, 'message': 'Measurement deleted'})

@app.route('/api/delete-customer/<int:customer_id>', methods=['DELETE'])
@admin_required
def delete_customer(customer_id):
    conn = get_db()
    # Delete customer and all related data
    conn.execute('DELETE FROM measurements WHERE customer_id = ?', (customer_id,))
    conn.execute('DELETE FROM orders WHERE customer_id = ?', (customer_id,))
    conn.execute('DELETE FROM customers WHERE id = ?', (customer_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True, 'message': 'Customer and related data deleted'})

@app.route('/api/ai-assistant', methods=['POST'])
def ai_assistant():
    data = request.get_json()
    msg = data.get('message', '').lower()
    
    responses = {
        'hello': f'Hello! Welcome to {BOUTIQUE_INFO["name"]}. How can I help you today?',
        'bridal': f'Bridal stitching starts from ₹15,000 and takes 15-20 days. Bridal blouse from ₹2,000!',
        'blouse': f'Designer blouse: ₹700-1,500 (4-5 days), Bridal blouse: ₹2,000+ (7-10 days)',
        'lehenga': f'Lehenga stitching starting from ₹10,000. Takes 10-15 days. Perfect for your special day!',
        'price': f'Bridal: ₹15,000+, Lehenga: ₹10,000+, Designer Blouse: ₹700-1,500, Saree Fall: ₹300-600',
        'time': f'Bridal: 15-20 days, Lehenga: 10-15 days, Blouse: 4-5 days, Saree Fall: 2-3 days',
        'contact': f'Call us at {BOUTIQUE_INFO["phone"]} or WhatsApp {BOUTIQUE_INFO["whatsapp"]}',
        'mangam': 'We specialize in mangam work! Visit our Mangam Work gallery to see our designs.',
        'default': 'I can help with our services, prices, mangam work. What would you like to know?'
    }
    
    response = responses.get('default')
    for key in responses:
        if key in msg:
            response = responses[key]
            break
    
    return jsonify({'response': response})

if __name__ == '__main__':
    print("\n" + "="*70)
    print("🎨 SRI DATTA DESIGNER BOUTIQUE - COMPLETE WEBSITE")
    print("="*70)
    print(f"\n👗 Boutique: {BOUTIQUE_INFO['name']}")
    print(f"📍 Location: Kukatpally, Hyderabad")
    print(f"👤 Owner: {BOUTIQUE_INFO['founder']}")
    print(f"📞 Phone: {BOUTIQUE_INFO['phone']}")
    print("\n🌐 Access at: http://localhost:5000")
    print("🔐 Admin: http://localhost:5000/admin/login")
    print("   Username: admin | Password: sridatta2025")
    print("\n" + "="*70 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
