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

# Real Service Pricing
SERVICES = [
    {
        'id': 'bridal-stitching',
        'name': 'Bridal Stitching',
        'price': '₹15,000+',
        'time': '15-20 days',
        'description': 'Complete bridal outfit stitching with exquisite embroidery, embellishments, and perfect finishing for your special day.',
        'features': ['Custom Bridal Designs', 'Premium Fabrics', 'Intricate Embroidery', 'Perfect Fit Guarantee']
    },
    {
        'id': 'bridal-blouse',
        'name': 'Bridal Blouse Stitching',
        'price': '₹2,000-5,000',
        'time': '7-10 days',
        'description': 'Stunning bridal blouses with heavy work, designer patterns, and premium quality stitching.',
        'features': ['Heavy Work', 'Designer Patterns', 'Custom Embellishments', 'Bridal Collection']
    },
    {
        'id': 'designer-blouse',
        'name': 'Designer Blouse Stitching',
        'price': '₹700-1,500',
        'time': '4-5 days',
        'description': 'Contemporary designer blouses with trendy patterns, perfect fit, and quality craftsmanship.',
        'features': ['Modern Designs', 'Custom Neck Patterns', 'Perfect Fit', 'Premium Stitching']
    },
    {
        'id': 'lehenga',
        'name': 'Lehenga Stitching',
        'price': '₹10,000-25,000',
        'time': '10-15 days',
        'description': 'Beautiful lehengas for weddings, festivals, and special occasions with custom designs.',
        'features': ['Bridal & Party Wear', 'Custom Designs', 'Premium Fabrics', 'Expert Craftsmanship']
    },
    {
        'id': 'long-frock',
        'name': 'Long Frock Stitching',
        'price': '₹1,500-3,000',
        'time': '5-7 days',
        'description': 'Elegant long frocks for parties and special occasions with beautiful designs.',
        'features': ['Party Wear', 'Custom Designs', 'Comfortable Fit', 'Quality Fabrics']
    },
    {
        'id': 'anarkali',
        'name': 'Anarkali Stitching',
        'price': '₹2,000-4,000',
        'time': '7-10 days',
        'description': 'Traditional and contemporary Anarkali suits with flowing elegance and perfect fit.',
        'features': ['Traditional & Modern', 'Flowing Design', 'Custom Embroidery', 'Perfect Fit']
    },
    {
        'id': 'salwar-suit',
        'name': 'Salwar Suit Stitching',
        'price': '₹800-2,000',
        'time': '4-6 days',
        'description': 'Comfortable and stylish salwar suits for daily wear and special occasions.',
        'features': ['Daily & Party Wear', 'Comfortable Fit', 'Various Styles', 'Quality Stitching']
    },
    {
        'id': 'churidar',
        'name': 'Churidar Stitching',
        'price': '₹700-1,500',
        'time': '3-5 days',
        'description': 'Classic churidar suits with perfect fitting and elegant designs.',
        'features': ['Perfect Fit', 'Elegant Designs', 'Comfortable', 'Quick Service']
    },
    {
        'id': 'kids-wear',
        'name': 'Kids Wear Stitching',
        'price': '₹500-2,000',
        'time': '4-6 days',
        'description': 'Adorable custom outfits for children - birthday specials, traditional wear, and party dresses.',
        'features': ['Birthday Specials', 'Traditional & Western', 'Comfortable Fabrics', 'Cute Designs']
    },
    {
        'id': 'party-wear',
        'name': 'Party Wear Stitching',
        'price': '₹2,000-5,000',
        'time': '7-10 days',
        'description': 'Glamorous party wear outfits with contemporary designs and premium finishing.',
        'features': ['Contemporary Designs', 'Trendy Styles', 'Premium Quality', 'Perfect for Events']
    },
    {
        'id': 'saree-fall-pico',
        'name': 'Saree Fall & Pico',
        'price': '₹200-400',
        'time': '1-2 days',
        'description': 'Professional saree fall and pico work with neat finishing and quick turnaround.',
        'features': ['Quick Service', 'Neat Finishing', 'Color Matching', 'Affordable Pricing']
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
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS measurements (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER NOT NULL,
        measurement_type TEXT NOT NULL,
        shoulder REAL, bust REAL, waist REAL, hip REAL,
        length REAL, sleeve_length REAL, neck TEXT, notes TEXT,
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
    
    # Insert sample testimonials
    cursor.execute("SELECT COUNT(*) FROM testimonials")
    if cursor.fetchone()[0] == 0:
        sample = [
            ('Priya Sharma', 5, 'Absolutely stunning work! The blouse stitching was perfect. Highly recommend!', 'Blouse Stitching'),
            ('Ananya Reddy', 5, 'Best boutique in Hyderabad! My bridal lehenga was a dream come true.', 'Bridal Lehenga'),
            ('Meera Kumar', 5, 'Quick alterations service and perfect finishing. My go-to place!', 'Alterations')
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

@app.route('/gallery')
def gallery():
    category = request.args.get('category', 'all')
    designs = [
        {'id': 1, 'title': 'Designer Lehenga', 'category': 'lehenga', 'image': 'design1.jpg', 'price': '₹10,000+'},
        {'id': 2, 'title': 'Bridal Collection', 'category': 'bridal', 'image': 'design2.jpg', 'price': '₹15,000+'},
        {'id': 3, 'title': 'Showroom Interior', 'category': 'showroom', 'image': 'showroom.jpg', 'price': 'Visit Us'},
    ]
    return render_template('gallery.html', designs=designs, category=category, boutique=BOUTIQUE_INFO)

@app.route('/mangam-work')
def mangam_work():
    return render_template('mangam_work.html', boutique=BOUTIQUE_INFO)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        flash('Thank you! We will contact you soon.', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html', boutique=BOUTIQUE_INFO)

@app.route('/faq')
def faq():
    faqs = [
        {'q': 'How long does blouse stitching take?', 'a': 'Typically 4 days for regular blouse stitching.'},
        {'q': 'Do you provide home delivery?', 'a': 'Yes! Free delivery within 5km radius from Kukatpally.'},
        {'q': 'Can I bring my own fabric?', 'a': 'Absolutely! You can bring your own fabric and we\'ll create the perfect design.'},
        {'q': 'What is your cancellation policy?', 'a': 'Cancellations accepted 24 hours before appointment. After measurement, 50% cost applies.'},
        {'q': 'Do you do alterations?', 'a': 'Yes, we handle all types of alterations with 2-day turnaround.'}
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
        phone = request.form.get('phone')
        password = request.form.get('password')
        conn = get_db()
        customer = conn.execute('SELECT * FROM customers WHERE phone = ? AND password = ?', (phone, password)).fetchone()
        conn.close()
        if customer:
            session['customer_id'] = customer['id']
            session['customer_name'] = customer['name']
            flash('Login successful!', 'success')
            return redirect(url_for('customer_dashboard'))
        flash('Invalid credentials', 'error')
    return render_template('login.html', boutique=BOUTIQUE_INFO)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        phone = request.form.get('phone')
        email = request.form.get('email')
        password = request.form.get('password')
        
        conn = get_db()
        try:
            conn.execute('INSERT INTO customers (name, phone, email, password) VALUES (?, ?, ?, ?)',
                        (name, phone, email, password))
            conn.commit()
            customer_id = conn.execute('SELECT last_insert_rowid()').fetchone()[0]
            session['customer_id'] = customer_id
            session['customer_name'] = name
            flash('Registration successful!', 'success')
            conn.close()
            return redirect(url_for('customer_dashboard'))
        except:
            flash('Phone number already registered', 'error')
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
        data = request.form
        conn = get_db()
        conn.execute('''INSERT INTO measurements (customer_id, measurement_type, shoulder, bust, waist, hip, length, sleeve_length, neck, notes)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                    (session['customer_id'], data['type'], data.get('shoulder'), data.get('bust'),
                     data.get('waist'), data.get('hip'), data.get('length'), 
                     data.get('sleeve_length'), data.get('neck'), data.get('notes', '')))
        conn.commit()
        conn.close()
        flash('Measurements saved!', 'success')
        return redirect(url_for('customer_dashboard'))
    return render_template('measurement.html', boutique=BOUTIQUE_INFO)

@app.route('/customer/dashboard')
@login_required
def customer_dashboard():
    conn = get_db()
    orders = conn.execute('SELECT * FROM orders WHERE customer_id = ? ORDER BY created_at DESC', 
                         (session['customer_id'],)).fetchall()
    measurements = conn.execute('SELECT * FROM measurements WHERE customer_id = ? ORDER BY created_at DESC',
                               (session['customer_id'],)).fetchall()
    conn.close()
    return render_template('customer_dashboard.html', orders=orders, measurements=measurements, boutique=BOUTIQUE_INFO)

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
        'orders': conn.execute('SELECT COUNT(*) FROM orders').fetchone()[0]
    }
    recent = conn.execute('SELECT * FROM appointments ORDER BY created_at DESC LIMIT 10').fetchall()
    conn.close()
    return render_template('admin_dashboard.html', stats=stats, appointments=recent, boutique=BOUTIQUE_INFO)

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect(url_for('index'))

@app.route('/api/ai-assistant', methods=['POST'])
def ai_assistant():
    data = request.get_json()
    msg = data.get('message', '').lower()
    
    responses = {
        'hello': f'Hello! Welcome to {BOUTIQUE_INFO["name"]}. How can I help you today?',
        'blouse': f'Our blouse stitching starts from ₹700 and takes 4 days. We offer custom design selection!',
        'lehenga': f'Bridal lehenga starting from ₹10,000. Takes 10 days. Perfect for your special day!',
        'price': f'Blouse: ₹700, Lehenga: ₹10,000, Alterations: ₹200, Kids Wear: ₹2,000',
        'time': f'Blouse: 4 days, Lehenga: 10 days, Alterations: 2 days, Kids: 6 days',
        'appointment': 'Click "Book Visit" to schedule an appointment. We are open Mon-Sat 10AM-9PM!',
        'contact': f'Call us at {BOUTIQUE_INFO["phone"]} or WhatsApp {BOUTIQUE_INFO["whatsapp"]}',
        'default': 'I can help with our services, prices, booking appointments. What would you like to know?'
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
