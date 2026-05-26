# Quick Start Guide - University Clearance System

## 🚀 Getting Started in 5 Minutes

### Prerequisites
- Python 3.9+ installed
- pip (Python package manager)
- PostgreSQL or MySQL (optional - SQLite works for development)

### Step 1: Extract and Navigate
```bash
cd "c:\Users\Max\Desktop\Blockcahin clearance system\clearance_system"
```

### Step 2: Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Initialize Database
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### Step 5: Create Sample Data
```bash
python manage.py populate_initial_data
```

### Step 6: Run Development Server
```bash
python manage.py runserver
```

Visit: **http://localhost:8000** in your browser

---

## 👥 Test Accounts

### Admin Account
- **URL**: http://localhost:8000/admin
- Use the superuser credentials you created in Step 4

### Student Account
- **URL**: http://localhost:8000/register
- Create a new account with any email and password

### Department Officer
1. Create a superuser account
2. Go to admin panel
3. Add a staff user with same name as a department officer
4. Login to access department dashboard

---

## 📱 Key Features to Try

### For Students:
1. Register and create an account
2. Click "Start Clearance" to initiate clearance process
3. View department statuses
4. Track progress in real-time
5. Download certificate when complete

### For Department Officers:
1. Login with department officer account
2. View pending clearance requests
3. Approve or reject with remarks
4. Records automatically save to blockchain

### For Admin:
1. Access admin panel at `/admin`
2. Manage departments and users
3. View blockchain logs
4. Monitor system activity

---

## 🔧 Configuration

### Basic Settings
Edit `clearance_system/settings.py`:
- `DEBUG = True` (for development)
- `ALLOWED_HOSTS = ['*']` (for testing)
- Database configuration

### Blockchain Setup
To enable blockchain features:

1. **Install Ganache**:
   ```bash
   npm install -g ganache-cli
   ```

2. **Start Ganache**:
   ```bash
   ganache-cli --host 0.0.0.0 --port 8545
   ```

3. **Deploy Smart Contract**:
   - Copy `UniversityClearance.sol` to Remix IDE
   - Compile and deploy to Ganache
   - Update contract address in settings

---

## 📊 Database Models

The system includes:
- **Students**: Student profiles and information
- **Departments**: University departments
- **ClearanceRequests**: Clearance status tracking
- **BlockchainRecords**: Immutable transaction logs
- **Certificates**: Digital clearance certificates
- **Notifications**: System notifications
- **ActivityLogs**: Audit trails

---

## 🛡️ Security Features

✅ Password hashing and encryption
✅ CSRF protection enabled
✅ SQL injection prevention (Django ORM)
✅ Role-based access control
✅ Session authentication
✅ Activity logging
✅ Blockchain immutability

---

## 🎨 Customization

### Change Colors
Edit `core/static/css/style.css`:
```css
:root {
    --primary-color: #003d82;
    --secondary-color: #0066cc;
    --accent-color: #00a86b;
}
```

### Add New Departments
Use Django admin panel or management command:
```bash
python manage.py populate_initial_data
```

### Customize Templates
Edit HTML files in `core/templates/`

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### Issue: "No such table: core_student"
```bash
python manage.py migrate
```

### Issue: Static files not loading
```bash
python manage.py collectstatic
```

### Issue: Port 8000 already in use
```bash
python manage.py runserver 8001
```

---

## 📦 Project Structure

```
clearance_system/
├── clearance_system/          # Project config
├── core/                      # Main app
│   ├── models.py              # Database models
│   ├── views.py               # Business logic
│   ├── urls.py                # URL routing
│   ├── templates/             # HTML templates
│   └── static/                # CSS, JS, images
├── blockchain/                # Blockchain integration
├── manage.py                  # Django CLI
└── requirements.txt           # Dependencies
```

---

## 🚢 Deployment

### For Production:

1. **Install Gunicorn**:
   ```bash
   pip install gunicorn
   ```

2. **Collect Static Files**:
   ```bash
   python manage.py collectstatic --noinput
   ```

3. **Run Gunicorn**:
   ```bash
   gunicorn clearance_system.wsgi:application --bind 0.0.0.0:8000
   ```

### Using Docker:
```bash
docker build -t clearance-system .
docker run -p 8000:8000 clearance-system
```

---

## 📚 Additional Resources

- Django Documentation: https://docs.djangoproject.com
- Bootstrap Docs: https://getbootstrap.com/docs
- Web3.py Docs: https://web3py.readthedocs.io
- Solidity Docs: https://docs.soliditylang.org

---

## 💡 Tips & Best Practices

1. **Use virtual environments** to isolate dependencies
2. **Backup database** before migrations
3. **Test locally** before deployment
4. **Use environment variables** for sensitive data
5. **Enable HTTPS** in production
6. **Monitor blockchain transactions** regularly

---

## ❓ Support & Help

- Check README.md for detailed documentation
- Review Django logs in `logs/clearance.log`
- Check browser console for frontend errors
- Verify database connection settings

---

**Enjoy using the University Clearance System! 🎓**
