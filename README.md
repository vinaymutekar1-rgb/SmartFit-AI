  # SmartFit-AI

A comprehensive fitness tracking web application built with Flask that helps users monitor their health metrics, track workouts, and calculate BMI.

## Features

- **User Authentication**: Secure registration and login system with password hashing
- **BMI Calculator**: Calculate and track Body Mass Index over time
- **Workout Tracker**: Log workouts with duration, calories burned, and notes
- **Dashboard**: View personalized fitness statistics and recent activities
- **Admin Panel**: Manage users and view system-wide statistics
- **Responsive Design**: Modern, mobile-friendly interface

## Project Structure

```
SmartFit-AI/
│
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
├── static/
│   ├── style.css          # CSS styling
│   └── images/            # Image assets
│
├── templates/
│   ├── index.html         # Home page
│   ├── login.html         # Login page
│   ├── register.html      # Registration page
│   ├── dashboard.html     # User dashboard
│   ├── bmi.html           # BMI calculator
│   ├── workouts.html      # Workout tracker
│   └── admin.html         # Admin panel
│
├── database/
│   └── smartfit.db        # SQLite database (auto-created)
│
└── screenshots/           # Application screenshots
    ├── dashboard.png
    ├── bmi.png
    ├── workouts.png
    └── admin.png
```

## Installation

1. **Clone or download the project**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Access the application**:
   Open your browser and navigate to `http://127.0.0.1:5000`

## Default Admin Credentials

- **Username**: admin
- **Password**: admin123

## Database Schema

### Users Table
- id (Primary Key)
- username (Unique)
- email (Unique)
- password (Hashed)
- is_admin (Boolean)
- created_at (Timestamp)

### BMI Records Table
- id (Primary Key)
- user_id (Foreign Key)
- weight (Real)
- height (Real)
- bmi (Real)
- category (Text)
- recorded_at (Timestamp)

### Workouts Table
- id (Primary Key)
- user_id (Foreign Key)
- workout_type (Text)
- duration (Integer - minutes)
- calories_burned (Integer)
- notes (Text)
- workout_date (Timestamp)

## Usage

### For Regular Users:
1. Register a new account
2. Login with your credentials
3. Access the dashboard to view your fitness overview
4. Use the BMI calculator to track your body mass index
5. Log workouts to monitor your fitness activities

### For Admins:
1. Login with admin credentials
2. Access the admin panel to view all users
3. Monitor system-wide statistics
4. Manage user accounts

## Features in Detail

### BMI Calculator
- Input weight (kg) and height (m)
- Automatic BMI calculation
- Category classification (Underweight, Normal, Overweight, Obese)
- Historical tracking of BMI records

### Workout Tracker
- Log various workout types
- Track duration and calories burned
- Add notes for each workout
- View complete workout history

### Dashboard
- Latest BMI information
- Recent workout activities
- Total workouts count
- Total calories burned

## Security Features

- Password hashing using SHA-256
- Session-based authentication
- Admin role-based access control
- SQL injection prevention with parameterized queries

## Technologies Used

- **Backend**: Flask (Python)
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3, JavaScript
- **Security**: hashlib for password hashing

## Future Enhancements

- AI-powered workout recommendations
- Nutrition tracking
- Progress charts and graphs
- Social features (friend connections)
- Mobile app integration
- Export data functionality

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, please create an issue in the project repository.
Developed by Vinay Mutekar
