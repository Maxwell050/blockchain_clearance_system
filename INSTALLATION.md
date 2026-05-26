# Installation & Deployment Guide

## 📋 Complete Setup Instructions

### Phase 1: Environment Setup

#### Step 1.1: Install Python & Git
- Download Python 3.9+ from python.org
- Download Git from git-scm.com
- Verify installation:
  ```bash
  python --version
  git --version
  ```

#### Step 1.2: Create Virtual Environment
```bash
cd "c:\Users\Max\Desktop\Blockcahin clearance system\clearance_system"

# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Step 1.3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Check installation:
```bash
pip list
```

---

### Phase 2: Database Setup

#### Step 2.1: Initialize Django
```bash
python manage.py makemigrations
python manage.py migrate
```

Output should show:
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions, core
```

#### Step 2.2: Create Admin User
```bash
python manage.py createsuperuser
```

Follow prompts:
- **Username**: admin
- **Email**: admin@university.edu
- **Password**: (your choice)

#### Step 2.3: Populate Initial Data
```bash
python manage.py populate_initial_data
```

This creates:
- 8 departments (Library, Finance, Hostel, ICT, etc.)
- Department officers
- Initial configuration

Verify: Go to http://localhost:8000/admin and check Departments table

---

### Phase 3: Run Application

#### Step 3.1: Start Development Server
```bash
python manage.py runserver
```

Expected output:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

#### Step 3.2: Access Application
- **Main Site**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
- **Login**: http://localhost:8000/login
- **Register**: http://localhost:8000/register

#### Step 3.3: Create Test Accounts
1. **Student Account**:
   - Click "Register"
   - Fill form with:
     - First Name: John
     - Last Name: Doe
     - Email: john@student.edu
     - Student ID: U2021/CS/0456
     - Phone: +254 712 345 678
     - Program: BSc. Computer Science
     - Level: 200
     - Password: TestPass123!
   - Click "Create Account"

2. **Admin Login**:
   - Go to http://localhost:8000/admin
   - Use credentials from Step 2.2
   - Navigate to create department officer accounts

---

### Phase 4: Blockchain Setup (Optional)

#### Step 4.1: Install Ganache
```bash
npm install -g ganache-cli
```

Verify:
```bash
ganache-cli --version
```

#### Step 4.2: Start Blockchain Network
```bash
ganache-cli --host 0.0.0.0 --port 8545 --mnemonic "test test test test test test test test test test test junk"
```

Output shows:
```
Ganache CLI v7.x.x
Listening on 127.0.0.1:8545
```

#### Step 4.3: Deploy Smart Contract

Option A - Using Remix IDE:
1. Go to https://remix.ethereum.org
2. Create new file: `UniversityClearance.sol`
3. Copy content from `blockchain/UniversityClearance.sol`
4. Compile (Compiler: 0.8.0+)
5. Deploy to Ganache network
6. Copy contract address

Option B - Using Truffle:
```bash
npm install -g truffle
cd blockchain
truffle init
cp UniversityClearance.sol contracts/
truffle compile
truffle migrate --network ganache
```

#### Step 4.4: Update Configuration
Edit `clearance_system/settings.py`:
```python
BLOCKCHAIN_CONFIG = {
    'WEB3_PROVIDER': 'http://127.0.0.1:8545',
    'CONTRACT_ADDRESS': '0x...', # From deployment
    'ACCOUNT_ADDRESS': '0x...',  # Ganache account
    'PRIVATE_KEY': '0x...',      # Private key
}
```

---

### Phase 5: Production Deployment

#### Option A: Using Gunicorn + Nginx

1. **Install Production Dependencies**:
   ```bash
   pip install gunicorn psycopg2-binary whitenoise
   ```

2. **Prepare for Production**:
   ```bash
   python manage.py collectstatic --noinput
   ```

3. **Create Gunicorn Service**:
   Create file: `/etc/systemd/system/clearance.service`
   ```ini
   [Unit]
   Description=University Clearance System
   After=network.target

   [Service]
   Type=notify
   User=www-data
   WorkingDirectory=/var/www/clearance_system
   ExecStart=/var/www/clearance_system/venv/bin/gunicorn \
       --workers 3 \
       --bind unix:/run/gunicorn.sock \
       clearance_system.wsgi:application

   [Install]
   WantedBy=multi-user.target
   ```

4. **Start Service**:
   ```bash
   sudo systemctl enable clearance
   sudo systemctl start clearance
   ```

#### Option B: Using Docker

1. **Create Dockerfile**:
   ```dockerfile
   FROM python:3.9
   
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   
   RUN python manage.py collectstatic --noinput
   
   CMD gunicorn clearance_system.wsgi:application --bind 0.0.0.0:8000
   ```

2. **Build and Run**:
   ```bash
   docker build -t clearance-system:latest .
   docker run -p 8000:8000 clearance-system:latest
   ```

#### Option C: Using Heroku

1. **Install Heroku CLI**:
   ```bash
   npm install -g heroku
   heroku login
   ```

2. **Create Heroku App**:
   ```bash
   heroku create clearance-system
   ```

3. **Add Environment Variables**:
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set DEBUG=False
   heroku config:set DATABASE_URL=postgres://...
   ```

4. **Deploy**:
   ```bash
   git push heroku main
   heroku run python manage.py migrate
   heroku open
   ```

---

### Phase 6: Testing

#### Unit Tests
```bash
python manage.py test core
```

#### Manual Testing Checklist
- [ ] Student registration works
- [ ] Login/logout functions
- [ ] Start clearance process
- [ ] Department approval works
- [ ] Blockchain recording works
- [ ] Notifications display
- [ ] Certificate generation
- [ ] Admin dashboard loads
- [ ] Responsive on mobile

#### Performance Testing
```bash
# Using Apache Bench
ab -n 100 -c 10 http://localhost:8000/dashboard/
```

---

### Phase 7: Troubleshooting

#### Common Issues

**Issue**: ModuleNotFoundError: No module named 'django'
```bash
pip install -r requirements.txt
```

**Issue**: "Port 8000 already in use"
```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill process (Windows)
taskkill /PID <PID> /F

# Or use different port
python manage.py runserver 8001
```

**Issue**: Database errors
```bash
# Reset database
python manage.py migrate --run-syncdb
python manage.py populate_initial_data
```

**Issue**: Static files not loading
```bash
python manage.py collectstatic --noinput
```

**Issue**: Blockchain connection error
- Ensure Ganache is running on port 8545
- Check WEB3_PROVIDER setting
- Verify MetaMask network configuration

#### Debug Mode
Enable debug logging:
```python
# settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'DEBUG',
    },
}
```

---

### Phase 8: Maintenance

#### Regular Tasks

1. **Weekly**:
   - Check error logs
   - Monitor blockchain transactions
   - Review user activity

2. **Monthly**:
   - Database backup
   - Security updates
   - Performance optimization

3. **Quarterly**:
   - Audit access logs
   - Update dependencies
   - Code review

#### Backup Procedure
```bash
# Database backup
python manage.py dumpdata > backup.json

# Restore
python manage.py loaddata backup.json
```

---

## 📊 System Requirements

### Minimum
- 2GB RAM
- 1GB Storage
- Single Core CPU

### Recommended
- 4GB RAM
- 10GB Storage
- Dual Core CPU

### Network
- Stable internet (for blockchain)
- Ports 8000 (Django), 8545 (Ganache) available

---

## 🔐 Security Checklist

Before Production:
- [ ] Change `SECRET_KEY` in settings
- [ ] Set `DEBUG = False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Enable HTTPS (SSL/TLS)
- [ ] Set secure database password
- [ ] Configure CSRF_TRUSTED_ORIGINS
- [ ] Enable security headers
- [ ] Setup logging and monitoring
- [ ] Configure backup strategy
- [ ] Review access permissions

---

## 📞 Support & Contacts

- **Admin Email**: admin@universityclearance.edu
- **Technical Support**: support@universityclearance.edu
- **Emergency**: +1-800-XXX-XXXX

---

## ✅ Installation Verification

After installation, verify all components:

```bash
# Check Python version
python --version

# Check Django version
django-admin --version

# Check database
python manage.py migrate --plan

# Check static files
python manage.py collectstatic --dry-run

# Test server startup
python manage.py runserver --check
```

All should complete without errors.

---

**Installation Complete! The system is ready for use.** 🎉
