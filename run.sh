#!/bin/bash
echo "========================================="
echo "   EventHub - Event Management System"
echo "========================================="
echo ""
echo "[1/4] Installing dependencies..."
pip install -r requirements.txt -q

echo "[2/4] Running database migrations..."
python manage.py makemigrations events --noinput
python manage.py migrate --noinput

echo "[3/4] Loading sample data..."
python seed_data.py

echo ""
echo "[4/4] Starting EventHub server..."
echo ""
echo "  🌐 Website:    http://127.0.0.1:8000"
echo "  🔧 Admin:      http://127.0.0.1:8000/admin/"
echo "  👤 Admin Login: admin / admin123"
echo ""
python manage.py runserver
