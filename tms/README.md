# Travel Management System (TMS)

A full-stack, responsive web application for managing travel packages and bookings with user authentication and admin panel. Built with Django, Bootstrap 5, and SQLite3.

---

## 🎯 Features Overview

### ✅ User Features
- **User Authentication**
  - Sign up with name, email, phone number, and password
  - Secure login and logout
  - Password encryption and validation
  - Email-based authentication

- **User Dashboard**
  - View available booking packages with full details
  - Book selected packages with date and traveler count
  - View booking history and current bookings
  - Track booking status (pending/confirmed/cancelled/completed)
  - Filter and search bookings by status

- **Package Browsing**
  - Browse all available packages
  - Search packages by name or destination
  - Filter by price range and duration
  - View detailed package information including price, description, and duration

- **Booking Management**
  - Make new bookings for packages
  - View booking details and history
  - Cancel bookings (when allowed)
  - Automatic price calculation based on number of travelers
  - Special requests for bookings

### ✅ Admin Features
- **Admin Authentication**
  - Separate admin login for administrators
  - Role-based access control

- **Package Management**
  - Add new travel packages
  - Edit existing packages (price, description, availability)
  - Delete packages
  - Upload package images
  - Manage package availability

- **Booking Management**
  - View all user bookings
  - Update booking status (pending/confirmed/cancelled/completed)
  - Search bookings by user name or email
  - Filter bookings by status
  - View detailed booking information

- **User Management**
  - View all registered users
  - Search users by name or email
  - View user booking history
  - Monitor user activity

- **Admin Dashboard**
  - Statistical overview of the system
  - Total packages, bookings, users, and revenue
  - Pending and confirmed booking counts
  - Recent bookings timeline
  - Quick action buttons

### ✅ Security Features
- Password encryption using Django's built-in authentication
- CSRF protection on all forms
- Input validation and sanitization
- SQL injection protection
- XSS protection
- Session-based authentication
- Role-based access control (RBAC)

### ✅ API Endpoints
- `GET /api/package/<id>/` - Get package details as JSON
- `GET /api/booking-summary/` - Get user booking summary
- `GET /api/admin-stats/` - Get admin statistics

---

## 🛠️ Technology Stack

**Frontend:**
- HTML5
- CSS3 (with Bootstrap 5)
- JavaScript (ES6+)
- Responsive design for mobile and desktop

**Backend:**
- Django 6.0.2
- Python 3.13.5
- SQLite3 Database
- Django ORM

**Features:**
- RESTful API design
- Form validation
- Error handling
- User-friendly templates

---

## 📋 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone/Download the Project
```bash
cd "path/to/travel management system/tms"
```

### Step 2: Create and Activate Virtual Environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Mac/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install django pillow
```

### Step 4: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Admin Account and Sample Data
```bash
python setup_data.py
```

This will create:
- **Admin Account**: admin@example.com | Password: Admin@123456
- **Test User**: user@example.com | Password: User@123456
- **8 Sample Packages**: Paris, Tokyo, New York, Dubai, Bali, Rome, Bangkok, London

### Step 6: Start Development Server
```bash
python manage.py runserver
```

Visit: `http://localhost:8000/`

---

## 🔑 Default Credentials

### Admin Login
- **Email**: admin@example.com
- **Password**: Admin@123456
- **Access**: http://localhost:8000/admin-login/

### Test User
- **Email**: user@example.com
- **Password**: User@123456
- **Access**: http://localhost:8000/login/

---

## 📱 Application URLs

### Public Pages
- **Home**: `/`
- **User Signup**: `/signup/`
- **User Login**: `/login/`
- **Admin Login**: `/admin-login/`

### User Authenticated Routes
- **Dashboard**: `/dashboard/`
- **Browse Packages**: `/packages/`
- **Book Package**: `/package/<id>/book/`
- **My Bookings**: `/my-bookings/`
- **Booking Details**: `/booking/<id>/`
- **Cancel Booking**: `/booking/<id>/cancel/`
- **Logout**: `/logout/`

### Admin Authenticated Routes
- **Admin Dashboard**: `/admin/dashboard/`
- **Manage Packages**: `/admin/packages/`
- **Add Package**: `/admin/package/add/`
- **Edit Package**: `/admin/package/<id>/edit/`
- **Delete Package**: `/admin/package/<id>/delete/`
- **Manage Bookings**: `/admin/bookings/`
- **Update Booking**: `/admin/booking/<id>/update/`
- **Booking Details**: `/admin/booking/<id>/detail/`
- **Manage Users**: `/admin/users/`

### API Routes
- **Package Details**: `/api/package/<id>/`
- **Booking Summary**: `/api/booking-summary/`
- **Admin Stats**: `/api/admin-stats/`

---

## 📦 Project Structure

```
tms/
├── manage.py                 # Django management script
├── setup_data.py            # Initial data setup script
├── db.sqlite3               # Database file
├── tms/                     # Project settings
│   ├── __init__.py
│   ├── settings.py          # Django configuration
│   ├── urls.py              # URL routing
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── travel/                  # Main application
│   ├── models.py            # Database models
│   ├── views.py             # Views and logic
│   ├── urls.py              # App URL routes
│   ├── forms.py             # Form validation
│   ├── admin.py             # Django admin config
│   ├── migrations/          # Database migrations
│   └── tests.py             # Unit tests
├── template/                # HTML templates
│   └── travel/
│       ├── base.html        # Base template
│       ├── home.html        # Home page
│       ├── signup.html      # Signup page
│       ├── login.html       # Login page
│       ├── admin_login.html # Admin login
│       ├── dashboard.html   # User dashboard
│       ├── packages_list.html # Browse packages
│       ├── book_package.html  # Booking form
│       ├── booking_detail.html # Booking details
│       ├── my_bookings.html   # Bookings list
│       ├── admin_dashboard.html
│       ├── manage_packages.html
│       ├── add_package.html
│       ├── edit_package.html
│       ├── delete_package.html
│       ├── manage_bookings.html
│       ├── update_booking.html
│       ├── admin_booking_detail.html
│       └── manage_users.html
├── static/                  # Static files (CSS, JS, images)
│   ├── css/
│   ├── js/
│   └── image/
└── .venv/                   # Virtual environment
```

---

## 📊 Database Schema

### Users Table
- Extended Django User model
- First name, last name, email, username
- Password (encrypted)

### UserProfile Model
- One-to-one relationship with User
- Phone number
- Is_admin flag for role-based access

### Package Model
- Package name and destination
- Description
- Price per person
- Duration (in days)
- Image (optional)
- Available status
- Created/updated timestamps

### Booking Model
- User (foreign key)
- Package (foreign key)
- Travel date
- Number of travelers
- Status (pending/confirmed/cancelled/completed)
- Total price (auto-calculated)
- Special requests
- Booking and update timestamps

---

## 🔐 Security Measures

✅ **Password Security**
- Minimum 8 characters
- Django password hashing (PBKDF2)
- Password validation

✅ **Form Security**
- CSRF tokens on all POST requests
- Form validation with custom validators
- Input sanitization

✅ **Access Control**
- Login required decorators on protected views
- User permission checks
- Admin-only access restrictions
- Role-based view access

✅ **Data Protection**
- SQL injection protection (Django ORM)
- XSS protection via template escaping
- Secure session management
- Email validation

---

## 🎨 UI Features

✅ **Responsive Design**
- Mobile-friendly layout
- Bootstrap 5 framework
- Responsive navigation bar
- Mobile-optimized forms

✅ **User Experience**
- Clean and intuitive interface
- Clear navigation structure
- Visual status indicators (badges)
- Success/error message notifications
- Loading states and feedback

✅ **Accessibility**
- Semantic HTML
- ARIA labels
- High contrast colors
- Keyboard navigation support

---

## 📈 Future Enhancements

Potential features for future versions:
- Payment integration (Stripe, PayPal)
- Email notifications
- Review and rating system
- Multi-language support
- Advanced analytics and reporting
- SMS notifications
- Travel insurance options
- Group booking discounts
- Itinerary planner
- Customer support chat
- Mobile app (React Native/Flutter)
- Real-time notifications
- Booking confirmations

---

## 🧪 Testing

### Manual Testing Checklist

**User Features:**
- [ ] Sign up with new account
- [ ] Login with credentials
- [ ] View packages list
- [ ] Search packages
- [ ] Book a package
- [ ] Cancel a booking
- [ ] View booking details
- [ ] Logout

**Admin Features:**
- [ ] Admin login
- [ ] Create new package
- [ ] Edit package details
- [ ] Delete package
- [ ] View all bookings
- [ ] Update booking status
- [ ] View user details
- [ ] View admin analytics

---

## 🐛 Troubleshooting

### Issue: "Python not found"
**Solution**: Ensure Python is installed and added to PATH
```bash
python --version
```

### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution**: Install required packages
```bash
pip install django pillow
```

### Issue: "No such table: travel_user"
**Solution**: Run migrations
```bash
python manage.py migrate
```

### Issue: Port 8000 already in use
**Solution**: Use a different port
```bash
python manage.py runserver 8080
```

---

## 📝 License

This project is created for educational purposes.

---

## 👨‍💻 Support

For issues or questions, refer to:
- Django Documentation: https://docs.djangoproject.com/
- Bootstrap Documentation: https://getbootstrap.com/docs/
- Python Documentation: https://docs.python.org/

---

## 📅 Version History

**v1.0.0 (February 13, 2026)**
- Initial release
- Complete user authentication system
- Full package booking functionality
- Admin panel and user management
- Responsive UI with Bootstrap 5
- RESTful API endpoints
- Form validation and security features

---

## 🎓 Learning Outcomes

This project demonstrates:
- Full-stack web development with Django
- Database design and relationships
- User authentication and authorization
- Form handling and validation
- Template rendering and static files
- RESTful API design
- Frontend development with Bootstrap
- Security best practices
- HTML5 form elements
- JavaScript interactivity
- Responsive design principles

---

**Happy Travels! 🌍✈️**
