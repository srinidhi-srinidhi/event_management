"""
Run this after migrations to add sample data:
  python seed_data.py
"""
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'eventhub.settings')
django.setup()

from django.contrib.auth.models import User
from events.models import Service, Review

# Create admin
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@eventhub.com', 'admin123')
    print("✅ Admin created: admin / admin123")

# Create vendor users
vendors = [
    {'username': 'royal_hall', 'name': 'Royal Grand Hall', 'email': 'royal@example.com'},
    {'username': 'sree_caterers', 'name': 'Sree Caterers', 'email': 'sree@example.com'},
    {'username': 'dream_decor', 'name': 'Dream Decor Studio', 'email': 'dream@example.com'},
    {'username': 'flash_photo', 'name': 'Flash Photography', 'email': 'flash@example.com'},
]

vendor_users = []
for v in vendors:
    user, created = User.objects.get_or_create(username=v['username'])
    if created:
        user.set_password('vendor123')
        user.first_name = v['name']
        user.email = v['email']
        user.save()
    vendor_users.append(user)

# Create sample services
services_data = [
    {
        'vendor': vendor_users[0], 'business_name': 'Royal Grand Hall', 'category': 'wedding',
        'subcategory': 'Venue/Hall', 'description': 'A majestic banquet hall in the heart of Vellore, perfect for grand weddings and receptions. AC hall with modern amenities, stage, lighting, and parking for 200 vehicles.',
        'city': 'Vellore', 'address': '42, Anna Salai, Vellore - 632001', 'phone': '9876543210',
        'email': 'royal@example.com', 'whatsapp': '9876543210', 'price_min': 50000, 'price_max': 200000,
        'capacity_min': 100, 'capacity_max': 800, 'is_featured': True,
    },
    {
        'vendor': vendor_users[1], 'business_name': 'Sree Caterers', 'category': 'wedding',
        'subcategory': 'Catering', 'description': 'Traditional South Indian catering specialists with 20+ years of experience. We serve pure vegetarian and non-vegetarian meals. Full catering packages available.',
        'city': 'Katpadi', 'address': '15, Gandhi Road, Katpadi', 'phone': '9876543211',
        'email': 'sree@example.com', 'whatsapp': '9876543211', 'price_min': 200, 'price_max': 600,
        'capacity_min': 50, 'capacity_max': 2000, 'is_featured': True,
    },
    {
        'vendor': vendor_users[2], 'business_name': 'Dream Decor Studio', 'category': 'wedding',
        'subcategory': 'Haldi', 'description': 'Specializing in Haldi ceremony decoration with fresh marigold flowers, yellow drapes, and traditional accessories. We create vibrant and Instagram-worthy setups.',
        'city': 'Vellore', 'address': '8, Nehru Street, Vellore', 'phone': '9876543212',
        'email': 'dream@example.com', 'whatsapp': '9876543212', 'price_min': 8000, 'price_max': 35000,
        'capacity_min': 20, 'capacity_max': 200, 'is_featured': False,
    },
    {
        'vendor': vendor_users[3], 'business_name': 'Flash Photography', 'category': 'wedding',
        'subcategory': 'Photography', 'description': 'Candid and traditional wedding photography and videography. Drone shots, albums, and same-day highlight reels available. 10+ years capturing Tamil Nadu weddings.',
        'city': 'Vellore', 'address': '22, KH Road, Vellore', 'phone': '9876543213',
        'email': 'flash@example.com', 'whatsapp': '9876543213', 'price_min': 25000, 'price_max': 80000,
        'capacity_min': 0, 'capacity_max': 0, 'is_featured': True,
    },
    {
        'vendor': vendor_users[0], 'business_name': 'Happy Kids Party Zone', 'category': 'birthday',
        'subcategory': 'Kids Party', 'description': 'Complete kids birthday party setup with bounce houses, game zones, clown entertainment, and themed decoration. Your child will love it!',
        'city': 'Vellore', 'address': '5, Bypass Road, Vellore', 'phone': '9876543214',
        'email': 'kids@example.com', 'whatsapp': '9876543214', 'price_min': 15000, 'price_max': 50000,
        'capacity_min': 20, 'capacity_max': 150, 'is_featured': False,
    },
    {
        'vendor': vendor_users[1], 'business_name': 'Corporate Hub Conference Centre', 'category': 'corporate',
        'subcategory': 'Conference', 'description': 'State-of-the-art conference facility with projectors, microphones, high-speed WiFi, and catering options. Ideal for product launches, seminars, and corporate meetings.',
        'city': 'Vellore', 'address': '100, Industrial Estate, Vellore', 'phone': '9876543215',
        'email': 'corp@example.com', 'whatsapp': '9876543215', 'price_min': 20000, 'price_max': 100000,
        'capacity_min': 20, 'capacity_max': 300, 'is_featured': False,
    },
]

created_services = []
for sd in services_data:
    s, created = Service.objects.get_or_create(
        business_name=sd['business_name'],
        defaults=sd
    )
    created_services.append(s)
    if created:
        print(f"✅ Service created: {s.business_name}")

# Sample reviews
reviews_data = [
    {'service': created_services[0], 'reviewer_name': 'Priya Ramesh', 'reviewer_email': 'priya@gmail.com', 'rating': 5, 'title': 'Dream wedding made real!', 'story': 'We booked Royal Grand Hall for our wedding reception and it was absolutely stunning. The staff were so helpful and the hall looked magical. Highly recommend!', 'event_type': 'Wedding Reception'},
    {'service': created_services[1], 'reviewer_name': 'Karthik Sundaram', 'reviewer_email': 'karthik@gmail.com', 'rating': 5, 'title': 'Food was amazing, guests loved it!', 'story': 'Sree Caterers did an outstanding job for our daughter\'s wedding. Traditional meals were authentic and delicious. Very punctual and professional.', 'event_type': 'Wedding Catering'},
    {'service': created_services[2], 'reviewer_name': 'Deepa Venkat', 'reviewer_email': 'deepa@gmail.com', 'rating': 5, 'title': 'Haldi ceremony decoration was breathtaking', 'story': 'The marigold decoration for our Haldi was Instagram-worthy! Dream Decor Studio set up everything beautifully with flowers everywhere. We got so many compliments.', 'event_type': 'Haldi Ceremony'},
    {'service': created_services[3], 'reviewer_name': 'Suresh Kumar', 'reviewer_email': 'suresh@gmail.com', 'rating': 5, 'title': 'Candid shots were priceless', 'story': 'Flash Photography captured our wedding perfectly. The candid shots were emotional and beautiful. Drone footage was incredible. Album quality is top notch.', 'event_type': 'Wedding Photography'},
]

for rd in reviews_data:
    r, created = Review.objects.get_or_create(
        service=rd['service'], reviewer_name=rd['reviewer_name'],
        defaults=rd
    )
    if created:
        print(f"✅ Review created: {r.reviewer_name}")

print("\n🎉 Sample data loaded successfully!")
print("Admin login: admin / admin123")
print("Website: http://127.0.0.1:8000")
