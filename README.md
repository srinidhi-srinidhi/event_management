# EventHub 🎉
Tamil Nadu's Event Services Marketplace

## Quick Start

### 1. Install dependencies
```
pip install -r requirements.txt
```

### 2. Run migrations
```
python manage.py makemigrations
python manage.py migrate
```

### 3. Create admin account
```
python manage.py createsuperuser
```

### 4. Start the server
```
python manage.py runserver
```

### 5. Open in browser
- Main Website: http://127.0.0.1:8000/
- Admin Panel:  http://127.0.0.1:8000/admin/

## Features
- Public browsing (no login needed for customers)
- Vendor registration & login
- Add/Edit/Delete service listings
- Smart category + subcategory system
- Budget Planner tool
- AI Recommender chatbot
- Event Stories (reviews with photos)
- Enquiry system
- Admin portal via Django admin

## Portal Structure
- Customers: Browse freely, no login
- Vendors: Register/login to manage listings
- Admin: /admin/ with superuser credentials
