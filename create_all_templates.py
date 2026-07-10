#!/usr/bin/env python3
"""
This script creates all remaining HTML templates for the website
Run this after downloading to generate all pages
"""

import os

TEMPLATES_DIR = "templates"

# Ensure templates directory exists
os.makedirs(TEMPLATES_DIR, exist_ok=True)

templates = {
    "services.html": """{% extends "base.html" %}
{% block title %}Services - {{ boutique.name }}{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px; background: var(--gradient-light);">
    <div class="container">
        <h1 class="text-gradient" style="text-align: center; margin-bottom: 1rem;">Our Services</h1>
        <p style="text-align: center; font-size: 1.2rem; color: var(--brown-medium); margin-bottom: 3rem;">
            Premium custom tailoring with YOUR design choices
        </p>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(350px, 1fr)); gap: 2rem;">
            {% for service in services %}
            <div class="card" id="{{ service.id }}" style="padding: 2rem;">
                <h2 style="font-family: 'Cinzel', serif; color: var(--brown-dark); margin-bottom: 1rem;">{{ service.name }}</h2>
                <p style="font-size: 1.5rem; color: var(--gold-primary); font-weight: 700; margin-bottom: 0.5rem;">{{ service.price }}</p>
                <p style="color: var(--brown-medium); margin-bottom: 1.5rem;">⏱️ {{ service.time }}</p>
                <p style="margin-bottom: 1.5rem;">{{ service.description }}</p>
                <h4 style="margin-bottom: 0.8rem;">Features:</h4>
                <ul style="margin-bottom: 1.5rem;">
                    {% for feature in service.features %}
                    <li>{{ feature }}</li>
                    {% endfor %}
                </ul>
                <a href="{{ url_for('book_appointment') }}?service={{ service.id }}" class="btn btn-primary btn-full">Book This Service</a>
            </div>
            {% endfor %}
        </div>
    </div>
</section>
{% endblock %}""",

    "gallery.html": """{% extends "base.html" %}
{% block title %}Gallery - {{ boutique.name }}{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container">
        <h1 class="text-gradient" style="text-align: center; margin-bottom: 1rem;">Our Gallery</h1>
        <div style="text-align: center; margin-bottom: 3rem;">
            <button class="btn btn-outline btn-small filter-btn active" onclick="filterGallery('all')">All</button>
            <button class="btn btn-outline btn-small filter-btn" onclick="filterGallery('lehenga')">Lehenga</button>
            <button class="btn btn-outline btn-small filter-btn" onclick="filterGallery('bridal')">Bridal</button>
            <button class="btn btn-outline btn-small filter-btn" onclick="filterGallery('showroom')">Showroom</button>
        </div>
        <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 2rem;">
            {% for design in designs %}
            <div class="card gallery-item" data-category="{{ design.category }}" style="padding: 0; overflow: hidden;">
                <img src="{{ url_for('static', filename='images/' + design.image) }}" alt="{{ design.title }}" style="width: 100%; height: 300px; object-fit: cover;">
                <div style="padding: 1.5rem;">
                    <h3>{{ design.title }}</h3>
                    <p style="color: var(--gold-primary); font-weight: 700;">{{ design.price }}</p>
                    <a href="{{ url_for('book_appointment') }}" class="btn btn-primary btn-small">Request Similar</a>
                </div>
            </div>
            {% endfor %}
        </div>
    </div>
</section>
{% endblock %}""",

    "contact.html": """{% extends "base.html" %}
{% block title %}Contact Us - {{ boutique.name }}{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container">
        <h1 class="text-gradient" style="text-align: center; margin-bottom: 3rem;">Contact Us</h1>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 4rem;">
            <div>
                <h2 style="margin-bottom: 2rem;">Get In Touch</h2>
                <div style="margin-bottom: 2rem;">
                    <h4>📍 Address</h4>
                    <p>{{ boutique.address }}</p>
                </div>
                <div style="margin-bottom: 2rem;">
                    <h4>📞 Phone</h4>
                    <p><a href="tel:{{ boutique.phone }}">{{ boutique.phone }}</a></p>
                </div>
                <div style="margin-bottom: 2rem;">
                    <h4>💬 WhatsApp</h4>
                    <p><a href="https://wa.me/91{{ boutique.whatsapp }}">{{ boutique.whatsapp }}</a></p>
                </div>
                <div style="margin-bottom: 2rem;">
                    <h4>📧 Email</h4>
                    <p><a href="mailto:{{ boutique.email }}">{{ boutique.email }}</a></p>
                </div>
                <div>
                    <h4>⏰ Working Hours</h4>
                    <p>{{ boutique.working_hours }}</p>
                </div>
            </div>
            <div>
                <form method="POST" class="card" style="padding: 2rem;">
                    <h3 style="margin-bottom: 1.5rem;">Send Message</h3>
                    <div class="form-group">
                        <label>Name</label>
                        <input type="text" name="name" class="form-input" required>
                    </div>
                    <div class="form-group">
                        <label>Phone</label>
                        <input type="tel" name="phone" class="form-input" required>
                    </div>
                    <div class="form-group">
                        <label>Email</label>
                        <input type="email" name="email" class="form-input">
                    </div>
                    <div class="form-group">
                        <label>Message</label>
                        <textarea name="message" class="form-textarea" required></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary btn-full">Send Message</button>
                </form>
            </div>
        </div>
    </div>
</section>
{% endblock %}""",

    "faq.html": """{% extends "base.html" %}
{% block title %}FAQ - {{ boutique.name }}{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container" style="max-width: 900px;">
        <h1 class="text-gradient" style="text-align: center; margin-bottom: 3rem;">Frequently Asked Questions</h1>
        {% for faq in faqs %}
        <div class="card" style="margin-bottom: 1.5rem; padding: 1.5rem;">
            <h3 style="margin-bottom: 0.5rem;">{{ faq.q }}</h3>
            <p>{{ faq.a }}</p>
        </div>
        {% endfor %}
    </div>
</section>
{% endblock %}""",

    "privacy.html": """{% extends "base.html" %}
{% block title %}Privacy Policy - {{ boutique.name }}{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container" style="max-width: 900px;">
        <h1 class="text-gradient">Privacy Policy</h1>
        <p>Your privacy is important to us. This policy explains how we collect and use your information.</p>
        <h3>Information We Collect</h3>
        <p>We collect name, phone, email, and measurements for providing our services.</p>
        <h3>How We Use Information</h3>
        <p>Your information is used only for order processing and communication.</p>
    </div>
</section>
{% endblock %}""",

    "terms.html": """{% extends "base.html" %}
{% block title %}Terms & Conditions - {{ boutique.name }}{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container" style="max-width: 900px;">
        <h1 class="text-gradient">Terms & Conditions</h1>
        <h3>Cancellation Policy</h3>
        <p>Cancellations accepted 24 hours before appointment. After measurement, 50% of cost is non-refundable.</p>
        <h3>Delivery</h3>
        <p>We deliver on promised dates. Delays due to customer unavailability are not our responsibility.</p>
    </div>
</section>
{% endblock %}""",

    "login.html": """{% extends "base.html" %}
{% block title %}Login - {{ boutique.name }}{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container" style="max-width: 500px;">
        <div class="card" style="padding: 3rem;">
            <h1 style="text-align: center; margin-bottom: 2rem;">Customer Login</h1>
            <form method="POST">
                <div class="form-group">
                    <label>Phone Number</label>
                    <input type="tel" name="phone" class="form-input" required>
                </div>
                <div class="form-group">
                    <label>Password</label>
                    <input type="password" name="password" class="form-input" required>
                </div>
                <button type="submit" class="btn btn-primary btn-full">Login</button>
            </form>
            <p style="text-align: center; margin-top: 1.5rem;">
                Don't have an account? <a href="{{ url_for('register') }}">Register here</a>
            </p>
        </div>
    </div>
</section>
{% endblock %}""",

    "register.html": """{% extends "base.html" %}
{% block title %}Register - {{ boutique.name }}{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container" style="max-width: 500px;">
        <div class="card" style="padding: 3rem;">
            <h1 style="text-align: center; margin-bottom: 2rem;">Create Account</h1>
            <form method="POST">
                <div class="form-group">
                    <label>Full Name</label>
                    <input type="text" name="name" class="form-input" required>
                </div>
                <div class="form-group">
                    <label>Phone Number</label>
                    <input type="tel" name="phone" class="form-input" required>
                </div>
                <div class="form-group">
                    <label>Email</label>
                    <input type="email" name="email" class="form-input">
                </div>
                <div class="form-group">
                    <label>Password</label>
                    <input type="password" name="password" class="form-input" required>
                </div>
                <button type="submit" class="btn btn-primary btn-full">Register</button>
            </form>
            <p style="text-align: center; margin-top: 1.5rem;">
                Already have an account? <a href="{{ url_for('login') }}">Login here</a>
            </p>
        </div>
    </div>
</section>
{% endblock %}""",

    "book_appointment.html": """{% extends "base.html" %}
{% block title %}Book Appointment - {{ boutique.name }}{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container" style="max-width: 700px;">
        <div class="card" style="padding: 3rem;">
            <h1 style="text-align: center; margin-bottom: 2rem;">Book Your Visit</h1>
            <form method="POST">
                <div class="form-group">
                    <label>Full Name</label>
                    <input type="text" name="name" class="form-input" required>
                </div>
                <div class="form-group">
                    <label>Phone Number</label>
                    <input type="tel" name="phone" class="form-input" required>
                </div>
                <div class="form-group">
                    <label>Email</label>
                    <input type="email" name="email" class="form-input">
                </div>
                <div class="form-group">
                    <label>Service Required</label>
                    <select name="service" class="form-select" required>
                        <option value="">Select Service</option>
                        {% for service in services %}
                        <option value="{{ service.id }}">{{ service.name }} - {{ service.price }}</option>
                        {% endfor %}
                    </select>
                </div>
                <div class="form-row">
                    <div class="form-group">
                        <label>Preferred Date</label>
                        <input type="date" name="date" class="form-input" required>
                    </div>
                    <div class="form-group">
                        <label>Preferred Time</label>
                        <input type="time" name="time" class="form-input" required>
                    </div>
                </div>
                <div class="form-group">
                    <label>Additional Details</label>
                    <textarea name="message" class="form-textarea" rows="4"></textarea>
                </div>
                <button type="submit" class="btn btn-primary btn-full">Book Appointment</button>
            </form>
        </div>
    </div>
</section>
{% endblock %}""",

    "measurement.html": """{% extends "base.html" %}
{% block title %}Save Measurements - {{ boutique.name }}{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container" style="max-width: 700px;">
        <div class="card" style="padding: 3rem;">
            <h1 style="margin-bottom: 2rem;">Save Your Measurements</h1>
            <form method="POST">
                <div class="form-group">
                    <label>Measurement Type</label>
                    <select name="type" class="form-select" required>
                        <option value="blouse">Blouse</option>
                        <option value="lehenga">Lehenga</option>
                        <option value="kurti">Kurti</option>
                    </select>
                </div>
                <div class="form-row">
                    <div class="form-group">
                        <label>Shoulder (inches)</label>
                        <input type="number" step="0.1" name="shoulder" class="form-input">
                    </div>
                    <div class="form-group">
                        <label>Bust (inches)</label>
                        <input type="number" step="0.1" name="bust" class="form-input">
                    </div>
                </div>
                <div class="form-row">
                    <div class="form-group">
                        <label>Waist (inches)</label>
                        <input type="number" step="0.1" name="waist" class="form-input">
                    </div>
                    <div class="form-group">
                        <label>Hip (inches)</label>
                        <input type="number" step="0.1" name="hip" class="form-input">
                    </div>
                </div>
                <div class="form-row">
                    <div class="form-group">
                        <label>Length (inches)</label>
                        <input type="number" step="0.1" name="length" class="form-input">
                    </div>
                    <div class="form-group">
                        <label>Sleeve Length (inches)</label>
                        <input type="number" step="0.1" name="sleeve_length" class="form-input">
                    </div>
                </div>
                <div class="form-group">
                    <label>Neck Style</label>
                    <input type="text" name="neck" class="form-input" placeholder="e.g., Round, V-neck, Square">
                </div>
                <div class="form-group">
                    <label>Notes</label>
                    <textarea name="notes" class="form-textarea" rows="3"></textarea>
                </div>
                <button type="submit" class="btn btn-primary btn-full">Save Measurements</button>
            </form>
        </div>
    </div>
</section>
{% endblock %}""",

    "customer_dashboard.html": """{% extends "base.html" %}
{% block title %}My Dashboard - {{ boutique.name }}{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container">
        <h1 class="text-gradient">Welcome, {{ session.customer_name }}!</h1>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 2rem; margin-top: 2rem;">
            <div class="card" style="padding: 2rem;">
                <h2>My Orders</h2>
                {% if orders %}
                    {% for order in orders %}
                    <div style="border-bottom: 1px solid var(--gold-pale); padding: 1rem 0;">
                        <p><strong>{{ order.service }}</strong></p>
                        <p>Status: {{ order.status }}</p>
                        <a href="{{ url_for('order_status', order_id=order.id) }}">View Details</a>
                    </div>
                    {% endfor %}
                {% else %}
                    <p>No orders yet.</p>
                {% endif %}
            </div>
            <div class="card" style="padding: 2rem;">
                <h2>My Measurements</h2>
                {% if measurements %}
                    {% for m in measurements %}
                    <div style="border-bottom: 1px solid var(--gold-pale); padding: 1rem 0;">
                        <p><strong>{{ m.measurement_type }}</strong></p>
                        <p>Bust: {{ m.bust }}, Waist: {{ m.waist }}</p>
                    </div>
                    {% endfor %}
                {% else %}
                    <p>No measurements saved.</p>
                {% endif %}
                <a href="{{ url_for('measurement') }}" class="btn btn-primary btn-small">Add Measurement</a>
            </div>
        </div>
        <div style="margin-top: 2rem; text-align: center;">
            <a href="{{ url_for('book_appointment') }}" class="btn btn-primary">Book New Appointment</a>
            <a href="{{ url_for('logout') }}" class="btn btn-secondary">Logout</a>
        </div>
    </div>
</section>
{% endblock %}""",

    "order_status.html": """{% extends "base.html" %}
{% block title %}Order Status - {{ boutique.name }}{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container" style="max-width: 800px;">
        <h1 class="text-gradient">Order #{{ order.id }}</h1>
        <div class="card" style="padding: 3rem; margin-top: 2rem;">
            <h2>{{ order.service }}</h2>
            <div style="margin: 3rem 0;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 1rem;">
                    <div style="text-align: center;">
                        <div style="width: 50px; height: 50px; border-radius: 50%; background: {% if order.measurement_done %}var(--gold-primary){% else %}#ddd{% endif %}; margin: 0 auto 0.5rem;"></div>
                        <p>Measurement</p>
                    </div>
                    <div style="text-align: center;">
                        <div style="width: 50px; height: 50px; border-radius: 50%; background: {% if order.cutting_done %}var(--gold-primary){% else %}#ddd{% endif %}; margin: 0 auto 0.5rem;"></div>
                        <p>Cutting</p>
                    </div>
                    <div style="text-align: center;">
                        <div style="width: 50px; height: 50px; border-radius: 50%; background: {% if order.stitching_done %}var(--gold-primary){% else %}#ddd{% endif %}; margin: 0 auto 0.5rem;"></div>
                        <p>Stitching</p>
                    </div>
                    <div style="text-align: center;">
                        <div style="width: 50px; height: 50px; border-radius: 50%; background: {% if order.trial_done %}var(--gold-primary){% else %}#ddd{% endif %}; margin: 0 auto 0.5rem;"></div>
                        <p>Trial</p>
                    </div>
                    <div style="text-align: center;">
                        <div style="width: 50px; height: 50px; border-radius: 50%; background: {% if order.ready %}var(--gold-primary){% else %}#ddd{% endif %}; margin: 0 auto 0.5rem;"></div>
                        <p>Ready</p>
                    </div>
                </div>
            </div>
            {% if order.delivery_date %}
            <p><strong>Estimated Delivery:</strong> {{ order.delivery_date }}</p>
            {% endif %}
            <div style="margin-top: 2rem;">
                <a href="{{ url_for('customer_dashboard') }}" class="btn btn-secondary">Back to Dashboard</a>
                <a href="{{ url_for('contact') }}" class="btn btn-outline">Contact Us</a>
            </div>
        </div>
    </div>
</section>
{% endblock %}""",

    "admin_login.html": """{% extends "base.html" %}
{% block title %}Admin Login{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container" style="max-width: 500px;">
        <div class="card" style="padding: 3rem;">
            <h1 style="text-align: center; margin-bottom: 2rem;">Admin Login</h1>
            <form method="POST">
                <div class="form-group">
                    <label>Username</label>
                    <input type="text" name="username" class="form-input" required>
                </div>
                <div class="form-group">
                    <label>Password</label>
                    <input type="password" name="password" class="form-input" required>
                </div>
                <button type="submit" class="btn btn-primary btn-full">Login as Admin</button>
            </form>
            <p style="text-align: center; margin-top: 1rem; font-size: 0.9rem; color: var(--brown-medium);">
                Default: admin / sridatta2025
            </p>
        </div>
    </div>
</section>
{% endblock %}""",

    "admin_dashboard.html": """{% extends "base.html" %}
{% block title %}Admin Dashboard{% endblock %}
{% block content %}
<section style="padding: 120px 20px 60px;">
    <div class="container">
        <h1 class="text-gradient">Admin Dashboard</h1>
        <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 2rem; margin: 2rem 0;">
            <div class="card" style="padding: 2rem; text-align: center;">
                <h2 style="color: var(--gold-primary); font-size: 3rem;">{{ stats.appointments }}</h2>
                <p>Total Appointments</p>
            </div>
            <div class="card" style="padding: 2rem; text-align: center;">
                <h2 style="color: var(--gold-primary); font-size: 3rem;">{{ stats.pending }}</h2>
                <p>Pending</p>
            </div>
            <div class="card" style="padding: 2rem; text-align: center;">
                <h2 style="color: var(--gold-primary); font-size: 3rem;">{{ stats.customers }}</h2>
                <p>Total Customers</p>
            </div>
            <div class="card" style="padding: 2rem; text-align: center;">
                <h2 style="color: var(--gold-primary); font-size: 3rem;">{{ stats.orders }}</h2>
                <p>Total Orders</p>
            </div>
        </div>
        <div class="card" style="padding: 2rem;">
            <h2>Recent Appointments</h2>
            <table style="width: 100%; margin-top: 1rem;">
                <tr style="border-bottom: 2px solid var(--gold-pale);">
                    <th style="text-align: left; padding: 1rem;">Name</th>
                    <th style="text-align: left; padding: 1rem;">Phone</th>
                    <th style="text-align: left; padding: 1rem;">Service</th>
                    <th style="text-align: left; padding: 1rem;">Date</th>
                    <th style="text-align: left; padding: 1rem;">Status</th>
                </tr>
                {% for apt in appointments %}
                <tr style="border-bottom: 1px solid var(--gold-pale);">
                    <td style="padding: 1rem;">{{ apt.customer_name }}</td>
                    <td style="padding: 1rem;">{{ apt.phone }}</td>
                    <td style="padding: 1rem;">{{ apt.service }}</td>
                    <td style="padding: 1rem;">{{ apt.appointment_date }}</td>
                    <td style="padding: 1rem;">{{ apt.status }}</td>
                </tr>
                {% endfor %}
            </table>
        </div>
        <div style="margin-top: 2rem;">
            <a href="{{ url_for('admin_logout') }}" class="btn btn-secondary">Logout</a>
        </div>
    </div>
</section>
{% endblock %}"""
}

print("🎨 Creating All Template Files...")
print("="*60)

for filename, content in templates.items():
    filepath = os.path.join(TEMPLATES_DIR, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✅ Created: {filename}")

print("="*60)
print(f"\n✨ SUCCESS! Created {len(templates)} template files")
print("\nAll pages are now ready to run!")
print("\nNext steps:")
print("1. pip install -r requirements.txt")
print("2. python app.py")
print("3. Open http://localhost:5000\n")

