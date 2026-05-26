# Blockchain-Based University Clearance System

A comprehensive web-based application built with Python Django and blockchain technology to automate and secure the university clearance process.

## Features

✅ **Student Module**
- Online clearance request submission
- Real-time clearance progress tracking
- Department approval status viewing
- Digital certificate generation and download
- Notification system for approvals/rejections

✅ **Department Module**
- View pending clearance requests
- Approve or reject clearance with remarks
- Blockchain transaction verification
- Activity logging

✅ **Admin Module**
- System dashboard with analytics
- User and department management
- Blockchain transaction monitoring
- Activity audit logs
- System configuration

✅ **Blockchain Features**
- Immutable clearance records on Ethereum
- Smart contracts for clearance logic
- QR code verification
- Transparent transaction history
- Certificate verification using blockchain

✅ **Security & Compliance**
- Role-based access control (RBAC)
- Session-based authentication
- CSRF protection
- Password encryption
- Secure blockchain transactions
- Activity logging and audit trails

## Technology Stack

### Frontend
- HTML5, CSS3, Bootstrap 5
- JavaScript (Vanilla & jQuery)
- Responsive design for desktop and mobile

### Backend
- Python 3.9+
- Django 4.2
- Django REST Framework
- PostgreSQL/MySQL

### Blockchain
- Ethereum
- Solidity Smart Contracts
- Web3.py
- Ganache (for local testing)
- MetaMask (for transactions)

### Tools & Services
- VS Code
- Git & GitHub
- Postman (API testing)
- Docker (optional deployment)

## Installation & Setup

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- PostgreSQL or MySQL (or use SQLite for development)
- Node.js (for blockchain tools)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd clearance_system
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Set Up Database
```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser for admin
python manage.py createsuperuser
```

### Step 5: Create Initial Data (Optional)
```bash
python manage.py shell
```

Then in the Python shell:
```python
from core.models import Department

# Create departments
departments = [
    {
        'department_code': 'LIB',
        'department_name': 'LIBRARY',
        'officer_name': 'John Librarian',
        'officer_email': 'library@university.edu'
    },
    {
        'department_code': 'FIN',
        'department_name': 'FINANCE',
        'officer_name': 'Jane Finance',
        'officer_email': 'finance@university.edu'
    },
    # Add more departments...
]

for dept_data in departments:
    Department.objects.get_or_create(**dept_data)

exit()
```

### Step 6: Run Development Server
```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

## Blockchain Setup

### Step 1: Install Ganache (Local Blockchain)
```bash
npm install -g ganache-cli
# or use Ganache GUI
```

### Step 2: Start Ganache
```bash
ganache-cli --host 0.0.0.0 --port 8545
```

### Step 3: Deploy Smart Contract

1. Install Truffle:
```bash
npm install -g truffle
```

2. Create a Truffle project in `blockchain/` directory:
```bash
cd blockchain
truffle init
```

3. Copy `UniversityClearance.sol` to `contracts/`

4. Deploy:
```bash
truffle compile
truffle migrate --network ganache
```

5. Update `settings.py` with contract address:
```python
BLOCKCHAIN_CONFIG = {
    'CONTRACT_ADDRESS': '0x...',  # from truffle output
    'ACCOUNT_ADDRESS': '0x...',
    'PRIVATE_KEY': '0x...',
}
```

## Usage

### For Students
1. Register an account with your student ID
2. Login to the dashboard
3. Click "Start Clearance" to begin the process
4. View clearance status for each department
5. Receive notifications when departments approve/reject
6. Download your clearance certificate once all approvals are received

### For Department Officers
1. Login with department credentials
2. View pending clearance requests
3. Review student information
4. Approve or reject with remarks
5. Records are automatically recorded on blockchain

### For Admin
1. Access admin dashboard
2. Monitor system statistics
3. View blockchain transactions
4. Manage users and departments
5. Review activity logs

## API Endpoints

### Authentication
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout
- `POST /register/` - Student registration

### Student
- `GET /dashboard/` - Student dashboard
- `POST /start-clearance/` - Initiate clearance
- `GET /clearance-details/` - View clearance status
- `GET /notifications/` - View notifications
- `GET /download-certificate/` - Download certificate

### Department
- `GET /department-dashboard/` - Department dashboard
- `POST /approve/<id>/` - Approve/reject clearance

### Admin
- `GET /admin-dashboard/` - Admin dashboard
- `GET /blockchain-logs/` - View blockchain transactions

## Project Structure

```
clearance_system/
├── clearance_system/         # Project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── core/                      # Main application
│   ├── models.py             # Database models
│   ├── views.py              # Views and logic
│   ├── forms.py              # Forms
│   ├── urls.py               # URL routing
│   ├── admin.py              # Admin configuration
│   ├── templates/            # HTML templates
│   └── static/               # Static files (CSS, JS)
├── blockchain/               # Blockchain integration
│   ├── web3_utils.py        # Web3.py utilities
│   └── UniversityClearance.sol  # Smart contract
├── manage.py                 # Django management
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## Database Schema

### Key Models
- **Student** - Student information and profiles
- **Department** - University departments
- **ClearanceRequest** - Clearance requests with status
- **BlockchainRecord** - Blockchain transaction records
- **ClearanceCertificate** - Generated certificates
- **Notification** - System notifications
- **ActivityLog** - Audit logs

## Security Considerations

1. **Authentication**: Django's built-in authentication system with password hashing
2. **Authorization**: Role-based access control (RBAC)
3. **CSRF Protection**: Django CSRF middleware enabled
4. **SQL Injection**: Protected by Django ORM
5. **Blockchain**: Immutable records ensure tamper-proof transactions
6. **Encryption**: Passwords and sensitive data encrypted

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution**: Activate virtual environment and install requirements
```bash
pip install -r requirements.txt
```

### Issue: Database connection error
**Solution**: Check database configuration in `settings.py` and ensure database is running

### Issue: Blockchain connection error
**Solution**: Ensure Ganache is running on port 8545
```bash
ganache-cli --host 0.0.0.0 --port 8545
```

### Issue: Static files not loading
**Solution**: Collect static files
```bash
python manage.py collectstatic
```

## Deployment

### Using Gunicorn
```bash
pip install gunicorn
gunicorn clearance_system.wsgi:application --bind 0.0.0.0:8000
```

### Using Docker
```bash
docker build -t clearance-system .
docker run -p 8000:8000 clearance-system
```

### Using Heroku
```bash
heroku create <app-name>
git push heroku main
```

## Future Enhancements

- Mobile application (React Native)
- SMS notifications
- AI-powered chatbot for support
- Facial recognition login
- Multi-university support
- Advanced analytics and reports
- Email integration
- 2FA (Two-Factor Authentication)

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support

For support, email: support@universityclearance.edu
Or visit: https://www.universityclearance.edu/support

## Authors

- **Development Team** - Initial implementation
- **Blockchain Consultant** - Smart contract design

## Acknowledgments

- Django framework documentation
- Web3.py documentation
- Bootstrap for responsive design
- Ethereum community

---

**Powered by Blockchain Technology** 🚀
