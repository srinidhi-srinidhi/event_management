@echo off
echo ======================================
echo   EventHub - Setup Script (Windows)
echo ======================================

echo Installing dependencies...
py -m pip install -r requirements.txt

echo Running migrations...
py manage.py makemigrations
py manage.py migrate

echo Creating admin user...
py manage.py shell -c "from django.contrib.auth.models import User; User.objects.filter(username='admin').delete(); User.objects.create_superuser('admin','admin@eventhub.com','admin123'); print('Admin created: admin / admin123')"

echo.
echo Setup complete!
echo Run: py manage.py runserver
echo Open: http://127.0.0.1:8000
pause