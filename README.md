# RVM Recycling Rewards API


## 🎯 Task 1 Implementation

This project fulfills **Task 1: RVM Deposit & Rewards API** requirements:

- ✅ User registration/login (token-based auth)
- ✅ Deposit endpoint: logs weight, material type, and machine ID
- ✅ Auto-calculate reward points:
  - Plastic: 1 point/kg
  - Metal: 3 points/kg
  - Glass: 2 points/kg
- ✅ User summary endpoint: returns total recycled weight and points earned

## 🏗️ Project Structure

```
├── api/
│   ├── models.py          # Database models (User, RVM, Deposit, RewardWallet)
│   ├── serializers.py     # API serializers
│   ├── views.py          # API endpoints
│   ├── urls.py           # URL routing
│   ├── admin.py          # Django admin configuration
│   └── migrations/       # Database migrations
├── rvm_api/
│   ├── settings.py       # Django settings
│   └── urls.py          # Main URL configuration
├── requirements.txt      # Python dependencies
├── test_api.py          # Optional API testing script
├── setup_sample_data.py # Sample data setup script
└── README.md           # This file
```

## 🚀 Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

**Optional**: For testing, install requests:
```bash
pip install requests
```

### 2. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Sample Data
```bash
python setup_sample_data.py
```

### 4. Start Development Server
```bash
python manage.py runserver
```

**Optional**: Run test script
```bash
python test_api.py
```

The API will be available at `http://localhost:8000/api/`

## 🔐 Authentication

The API uses JWT (JSON Web Token) authentication:

- **Register**: `POST /api/register/`
- **Login**: `POST /api/login/`
- **Token Refresh**: `POST /api/token/refresh/`

Include the access token in the Authorization header:
```
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## 📊 Models & Logic

### User Model
- Extends Django's AbstractUser
- Has a `summary()` method for recycling statistics


### RVM Model (Recycling Vending Machine)
- Unique machine ID and location


### Deposit Model
- Links user, RVM, material type, and weight
- Auto-calculates points based on material:
  - **Plastic**: 1 point/kg
  - **Metal**: 3 points/kg  
  - **Glass**: 2 points/kg


### RewardWallet Model
- Tracks current balance
- One-to-one relationship with User

## 🔌 API Endpoints

### Public Endpoints (No Authentication Required)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/` | GET | API information and available endpoints |
| `/api/register/` | POST | User registration |
| `/api/login/` | POST | User login |
| `/api/rvms/` | GET | List all active RVMs |
| `/api/material-types/` | GET | Get material types and point values |

### Protected Endpoints (Authentication Required)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/profile/` | GET/PUT | Get/update user profile |
| `/api/summary/` | GET | Get user recycling summary |
| `/api/wallet/` | GET | Get user reward wallet |
| `/api/deposits/` | POST | Create recycling deposit |
| `/api/user-deposits/` | GET | List user's deposits |

## 📝 API Examples

### User Registration
```bash
POST /api/register/
{
    "username": "ahmed_user",
    "email": "ahmed@example.com",
    "password": "securepass123",
    "password_confirm": "securepass123",
    "phone_number": "+201234567890"
}
```

### User Login
```bash
POST /api/login/
{
    "username": "testuser",
    "password": "test123"
}
```

### Create Recycling Deposit
```bash
POST /api/deposits/
Authorization: Bearer YOUR_ACCESS_TOKEN
{
    "rvm": 1,
    "material_type": "plastic",
    "weight": 2.5
}
```

### Get User Summary
```bash
GET /api/summary/
Authorization: Bearer YOUR_ACCESS_TOKEN
```

Response:
```json
{
    "id": 1,
    "username": "testuser",
    "summary": {
        "username": "testuser",
        "total_weight_recycled": 5.5,
        "total_points_earned": 8,
        "deposit_count": 2,
        "last_deposit": "2024-01-15T10:30:00Z"
    }
}
```

## 🧪 Testing

Run the optional test script to verify all API endpoints:
```bash
python test_api.py
```

### Test Credentials
After running the setup script, you can use:
- **Admin**: username=`admin`, password=`admin123`
- **Test User**: username=`testuser`, password=`test123`

## 🔒 Security Features

- JWT token-based authentication
- Password validation and confirmation
- RVM status validation (only active RVMs accept deposits)
- Weight validation (must be positive)

## 🎨 Admin Interface

Access the Django admin at `http://localhost:8000/admin/` with admin credentials to:
- View and manage users
- Monitor RVMs and their status
- Track deposits and reward wallets
- View recycling statistics

---

**Built with Django & Django REST Framework** 