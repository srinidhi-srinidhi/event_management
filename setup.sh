#!/bin/bash
echo "======================================"
echo "  EventHub — Setup Script"
echo "======================================"
echo ""
pip install -r requirements.txt
echo ""
python manage.py makemigrations
python manage.py migrate
echo ""
echo "Creating superuser (admin)..."
python manage.py createsuperuser --username admin --email admin@eventhub.com --noinput 2>/dev/null || true
python manage.py shell -c "
from django.contrib.auth.models import User
u = User.objects.get(username='admin')
u.set_password('admin123')
u.save()
print('Admin password set to: admin123')
"
echo ""
echo "Loading sample data..."
python manage.py shell -c "
from django.contrib.auth.models import User
from events.models import Service, Review

users_data = [
    ('vendor1', 'Sri Murugan Grand Hall', 'vendor1@mail.com'),
    ('vendor2', 'Royal Caterers', 'vendor2@mail.com'),
    ('vendor3', 'Dream Decors', 'vendor3@mail.com'),
]
for uname, bname, email in users_data:
    u, created = User.objects.get_or_create(username=uname)
    if created:
        u.set_password('vendor123')
        u.first_name = bname
        u.email = email
        u.save()

v1 = User.objects.get(username='vendor1')
v2 = User.objects.get(username='vendor2')
v3 = User.objects.get(username='vendor3')

services = [
    {'vendor':v1,'business_name':'Sri Murugan Grand Hall','category':'wedding','subcategory':'Venue/Hall','description':'Premium wedding hall in the heart of Vellore with modern amenities, AC rooms, bridal suite, and parking for 200+ cars. Perfect for grand wedding receptions.','city':'Vellore','address':'No.12, Anna Salai, Vellore - 632001','phone':'9876543210','email':'srimurugan@mail.com','whatsapp':'9876543210','price_min':50000,'price_max':200000,'capacity_min':100,'capacity_max':1000,'is_featured':True},
    {'vendor':v2,'business_name':'Royal Caterers','category':'wedding','subcategory':'Catering','description':'Authentic Tamil Brahmin cuisine with 50+ varieties. We serve traditional sadhu with banana leaf for weddings, engagements, and all auspicious events.','city':'Vellore','address':'No.45, Gandhi Nagar, Vellore','phone':'9876543211','email':'royalcaterers@mail.com','price_min':350,'price_max':800,'capacity_min':50,'capacity_max':5000,'is_featured':True},
    {'vendor':v3,'business_name':'Dream Decors','category':'wedding','subcategory':'Decoration','description':'Complete wedding decoration services — stage setup, floral arrangements, lighting, balloon decoration, and customized wedding themes at affordable prices.','city':'Vellore','address':'18, Gandhi Road, Vellore','phone':'9876543212','email':'dreamdecors@mail.com','price_min':15000,'price_max':75000,'is_featured':False},
    {'vendor':v1,'business_name':'Haldi Ceremony Specialists','category':'wedding','subcategory':'Haldi','description':'Dedicated Haldi ceremony setup with marigold arrangements, yellow theme decoration, outdoor mattam setup, and complete Haldi ceremony coordination.','city':'Katpadi','address':'Near Railway Station, Katpadi','phone':'9876543213','email':'haldi@mail.com','price_min':8000,'price_max':25000,'is_featured':False},
    {'vendor':v2,'business_name':'CelebrateBig Events','category':'birthday','subcategory':'Kids Party','description':'Magical birthday parties for kids with theme decorations, return gifts, games, cartoon characters, and professional photography.','city':'Chennai','address':'45, OMR Road, Chennai','phone':'9876543214','email':'celebrate@mail.com','price_min':15000,'price_max':60000,'is_featured':True},
    {'vendor':v3,'business_name':'TechConf Solutions','category':'corporate','subcategory':'Conference','description':'Professional conference hall with HD projector, Dolby sound system, high-speed WiFi, and catering services. Ideal for corporate meetings and product launches.','city':'Chennai','address':'IT Park, Sholinganallur, Chennai','phone':'9876543215','email':'techconf@mail.com','price_min':25000,'price_max':150000,'capacity_min':50,'capacity_max':500,'is_featured':False},
]

for sdata in services:
    if not Service.objects.filter(business_name=sdata['business_name']).exists():
        Service.objects.create(**sdata)
        print(f'Created service: {sdata[\"business_name\"]}')

# Sample reviews
s1 = Service.objects.filter(category='wedding').first()
if s1 and not s1.reviews.exists():
    Review.objects.create(service=s1,reviewer_name='Priya Raman',reviewer_email='priya@mail.com',rating=5,title='Absolutely Perfect for Our Wedding!',story='We booked this hall for our wedding reception and it was beyond our expectations. The staff were very cooperative, the decoration team did an amazing job, and all our guests were impressed. Will definitely recommend to everyone!',event_type='Wedding Reception')
    Review.objects.create(service=s1,reviewer_name='Karthik S',reviewer_email='karthik@mail.com',rating=4,title='Great Experience Overall',story='Booked for our engagement ceremony. The hall was clean, spacious and well-maintained. Parking facility was excellent. Food was also amazing. Minor delay in setup but overall very satisfied.',event_type='Engagement')
print('Sample data loaded successfully!')
"
echo ""
echo "======================================"
echo "  Setup Complete!"
echo "======================================"
echo ""
echo "  Run the server:  python manage.py runserver"
echo "  Open browser:    http://127.0.0.1:8000"
echo "  Admin panel:     http://127.0.0.1:8000/admin/"
echo "  Admin login:     admin / admin123"
echo "  Vendor login:    vendor1 / vendor123"
echo "======================================"
