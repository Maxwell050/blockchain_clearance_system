# Blockchain-Based University Clearance System

A comprehensive web-based application using Python Django and blockchain technology for secure university clearance management.

## Project Overview

This system automates the university clearance process by:
- Enabling students to request clearance online
- Allowing departments to approve/reject digitally
- Recording all transactions on blockchain for transparency
- Generating blockchain-verified clearance certificates
- Providing real-time tracking and notifications

## Quick Start

### 1. Setup
```bash
python -m venv venv
venv\Scripts\activate  # or source venv/bin/activate on Mac/Linux
pip install -r requirements.txt
```

### 2. Database
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py populate_initial_data
```

### 3. Run
```bash
python manage.py runserver
```

Visit: `http://localhost:8000`

## Key Features Implemented

✅ **Student Module**
- Online registration and login
- Clearance request submission
- Real-time progress tracking (75% shown in dashboard)
- Department approval visualization
- Notifications system
- Digital certificate generation

✅ **Department Module**
- View assigned students
- Approve/reject clearance requests
- Add remarks and feedback
- Blockchain transaction recording
- Activity logging

✅ **Admin Dashboard**
- System-wide analytics
- User management
- Blockchain transaction monitoring
- Activity audit logs
- Department configuration

✅ **Blockchain Integration**
- Smart contracts (Solidity)
- Web3.py integration
- Immutable clearance records
- Transaction hashing
- Certificate verification
- Ganache local testing

✅ **Security**
- Password hashing (Django built-in)
- CSRF protection
- Role-based access control
- Session authentication
- Activity logging

## Technology Stack

| Layer | Technology |
|-------|-----------|
| Frontend | HTML5, CSS3, Bootstrap 5, JavaScript |
| Backend | Python, Django 4.2 |
| Database | SQLite (dev), PostgreSQL (prod) |
| Blockchain | Ethereum, Solidity, Web3.py |
| Tools | VS Code, Git, Postman |

## System Architecture

```
┌─────────────────────────────────────────────────────────┐
│ User Interface (HTML/CSS/Bootstrap)                     │
├─────────────────────────────────────────────────────────┤
│ Django Web Application (Views, Forms, Logic)            │
├─────────────────────────────────────────────────────────┤
│ Django ORM (Models & Database Layer)                    │
├─────────────────────────────────────────────────────────┤
│ PostgreSQL/MySQL Database                              │
├─────────────────────────────────────────────────────────┤
│ Blockchain Layer (Smart Contracts via Web3.py)         │
├─────────────────────────────────────────────────────────┤
│ Ethereum Network (Ganache for local testing)           │
└─────────────────────────────────────────────────────────┘
```

## File Structure

```
clearance_system/
├── clearance_system/
│   ├── settings.py           # Django configuration
│   ├── urls.py               # URL routing
│   ├── wsgi.py               # WSGI app
│   └── asgi.py               # ASGI app
├── core/
│   ├── models.py             # Database models (8 models)
│   ├── views.py              # Business logic views
│   ├── forms.py              # Django forms
│   ├── urls.py               # App URL routing
│   ├── admin.py              # Admin panel config
│   ├── apps.py               # App configuration
│   ├── templates/            # HTML templates
│   │   ├── base.html         # Base template
│   │   ├── auth/             # Authentication pages
│   │   ├── student/          # Student pages
│   │   ├── department/       # Department pages
│   │   └── admin/            # Admin pages
│   └── static/
│       ├── css/style.css     # Custom CSS
│       └── js/main.js        # JavaScript utilities
├── blockchain/
│   ├── web3_utils.py         # Blockchain utilities
│   └── UniversityClearance.sol # Smart contract
├── manage.py                 # Django CLI
├── requirements.txt          # Python dependencies
├── README.md                 # Full documentation
├── QUICKSTART.md            # Quick setup guide
└── .gitignore               # Git ignore rules
```

## Database Models

1. **Student** - Student information and profiles
2. **Department** - University departments
3. **ClearanceRequest** - Clearance requests with status
4. **BlockchainRecord** - Blockchain transaction logs
5. **ClearanceCertificate** - Generated certificates
6. **Notification** - System notifications
7. **ActivityLog** - Audit trails

## API Endpoints

### Authentication
- `POST /register/` - Student registration
- `POST /login/` - User login
- `POST /logout/` - User logout

### Student
- `GET /dashboard/` - Student dashboard
- `POST /start-clearance/` - Start clearance process
- `GET /clearance-details/` - View details
- `GET /notifications/` - View notifications
- `GET /api/notifications/` - API notifications

### Department
- `GET /department-dashboard/` - Department dashboard
- `POST /approve/<id>/` - Approve/reject clearance

### Admin
- `GET /admin-dashboard/` - Admin dashboard
- `GET /blockchain-logs/` - Blockchain transactions

## User Roles

| Role | Permissions | Access |
|------|-------------|--------|
| Student | Request clearance, view status, download certificate | `/dashboard/` |
| Department Officer | View requests, approve/reject, add remarks | `/department-dashboard/` |
| Admin | Manage all, view logs, blockchain monitoring | `/admin/` |

## Security Features

✅ **Authentication**
- Django authentication system
- Password hashing (PBKDF2)
- Session management

✅ **Authorization**
- Role-based access control
- Permission decorators on views
- User type checking

✅ **Data Protection**
- SQL injection prevention (Django ORM)
- CSRF token protection
- XSS prevention (template escaping)
- Secure password storage

✅ **Logging & Monitoring**
- Activity audit logs
- Login/logout tracking
- Action logging
- IP address recording

## Blockchain Integration

### Smart Contract Functions
- `registerStudent()` - Register student on blockchain
- `approveClearance()` - Record approval
- `rejectClearance()` - Record rejection
- `verifyCertificate()` - Verify certificate
- `getStudentStatus()` - Get clearance status

### Blockchain Manager (Python)
- `is_connected()` - Check blockchain connection
- `record_clearance()` - Record clearance on blockchain
- `verify_transaction()` - Verify transaction
- `get_transaction_details()` - Get transaction info

## Responsive Design

The system is fully responsive and works on:
- ✓ Desktop computers
- ✓ Tablets
- ✓ Mobile phones (iOS & Android)

## Future Enhancements

- Mobile application (React Native)
- SMS notifications
- AI chatbot support
- Facial recognition login
- Multi-university support
- Advanced analytics
- Email integration
- 2FA support

## License

MIT License - See LICENSE file

## Support

For support and questions:
- Email: support@universityclearance.edu
- Documentation: See README.md

---

**Built with ❤️ using Django and Blockchain Technology**
