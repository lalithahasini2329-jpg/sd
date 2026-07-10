# 🚀 HOW TO START THE WEBSITE

## ⚡ QUICK START

### **If you see "file is not a database" error:**

**Windows:**
```cmd
Double-click: QUICK_FIX.bat
Then run: python app.py
```

**Mac/Linux:**
```bash
python QUICK_FIX.py
python app.py
```

**OR manually:**
```bash
rm -rf database/
python app.py
```

---

## 📝 NORMAL START (No Errors)

```bash
# 1. Open terminal in FINAL_UPDATED folder

# 2. Install dependencies (first time only)
pip install -r requirements.txt

# 3. Run the app
python app.py

# 4. Open browser
http://localhost:5000
```

---

## 🎯 WHAT TO DO

### **Step 1: Fix Database (If Needed)**

**Choose ONE method:**

**Method A - Use Fix Script (Easiest):**
```bash
python QUICK_FIX.py
```

**Method B - Manual Delete:**
```bash
rm -rf database/
```

**Method C - Use Batch File (Windows):**
```
Double-click QUICK_FIX.bat
```

### **Step 2: Start Server**

```bash
python app.py
```

### **Step 3: Open Browser**

```
http://localhost:5000
```

---

## ✅ SUCCESS!

You should see:

```
🎨 SRI DATTA DESIGNER BOUTIQUE - COMPLETE WEBSITE
================================================

👗 Boutique: Sri Datta Designer Boutique
📍 Location: Kukatpally, Hyderabad
📞 Phone: 7997442224

🌐 Access at: http://localhost:5000
```

**Website is running!** 🎉

---

## 🔑 ADMIN LOGIN

```
URL: http://localhost:5000/admin/login
Username: admin
Password: sridatta2025
```

---

## 📞 QUICK COMMANDS

**Fix database:**
```bash
python QUICK_FIX.py
```

**Start server:**
```bash
python app.py
```

**Complete reset:**
```bash
rm -rf database/ && python app.py
```

**Stop server:**
```
Press Ctrl + C
```

---

## 🐛 TROUBLESHOOTING

### Error: "file is not a database"
**Fix:**
```bash
python QUICK_FIX.py
python app.py
```

### Error: "Address already in use"
**Fix:**
```bash
# Stop the old server first (Ctrl+C)
# Then start again
python app.py
```

### Error: "No module named 'flask'"
**Fix:**
```bash
pip install -r requirements.txt
python app.py
```

### Error: "python: command not found"
**Fix:**
```bash
# Try python3 instead
python3 app.py
```

---

## 📁 PROJECT STRUCTURE

```
FINAL_UPDATED/
├── app.py              ← Main application
├── QUICK_FIX.py        ← Database fix script
├── requirements.txt    ← Dependencies
├── database/           ← Auto-created on startup
│   └── boutique.db     ← Your data
├── static/             ← CSS, JS, Images
└── templates/          ← HTML pages
```

---

## 🎉 YOU'RE READY!

**Just run:** `python app.py`

**Then open:** http://localhost:5000

**Enjoy your boutique website!** ✨
