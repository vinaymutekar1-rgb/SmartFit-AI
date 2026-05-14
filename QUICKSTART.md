# SmartFit-AI Quick Start Guide

## 🚀 Getting Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Open Your Browser
Navigate to: **http://127.0.0.1:5000**

---

## 🔐 Login Credentials

### Admin Account (Pre-configured)
- **Username:** `admin`
- **Password:** `admin123`

### Create New User Account
1. Click "Register" on the home page
2. Fill in your details
3. Login with your new credentials

---

## 📱 Features Overview

### 1. **BMI Calculator** 📊
- Calculate your Body Mass Index
- Track BMI history over time
- Get health category classification

### 2. **Workout Tracker** 💪
- Log different types of workouts
- Track duration and calories burned
- Add notes to your workouts
- View complete workout history

### 3. **Dashboard** 📈
- View your fitness statistics
- See recent activities
- Monitor your progress

### 4. **Admin Panel** 🔧 (Admin only)
- View all registered users
- Monitor system statistics
- Manage user accounts

---

## 🎯 Quick Actions

### Register a New Account
```
Home → Register → Fill Form → Submit
```

### Calculate BMI
```
Login → BMI Calculator → Enter Weight & Height → Calculate
```

### Log a Workout
```
Login → Workouts → Fill Workout Form → Log Workout
```

### Access Admin Panel
```
Login as admin → Admin (in navigation)
```

---

## 🛠️ Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify `app.py`:
```python
if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5001)  # Change port here
```

### Database Issues
Delete `database/smartfit.db` and restart the application to recreate the database.

### Module Not Found
Ensure you've installed all dependencies:
```bash
pip install Flask Werkzeug
```

---

## 📂 Project Structure

```
SmartFit-AI/
├── app.py              # Main application
├── requirements.txt    # Dependencies
├── README.md          # Full documentation
├── QUICKSTART.md      # This file
├── static/
│   ├── style.css      # Styling
│   └── images/        # Image assets
├── templates/         # HTML templates
├── database/          # SQLite database
└── screenshots/       # App screenshots
```

---

## 💡 Tips

1. **First Time Setup**: The database is automatically created on first run
2. **Admin Access**: Use admin credentials to access the admin panel
3. **Data Persistence**: All data is stored in `database/smartfit.db`
4. **Responsive Design**: Works on desktop, tablet, and mobile devices

---

## 🎨 Customization

### Change Secret Key (Important for Production!)
Edit `app.py`:
```python
app.secret_key = 'your_unique_secret_key_here'
```

### Modify Colors
Edit `static/style.css` to change the color scheme.

---

## 📞 Need Help?

- Check the full README.md for detailed documentation
- Review the code comments in app.py
- Ensure Python 3.7+ is installed

---

**Enjoy tracking your fitness journey with SmartFit-AI! 💪🏃‍♂️🧘‍♀️**
