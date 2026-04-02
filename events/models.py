from django.db import models
from django.contrib.auth.models import User

EVENT_CATEGORIES = [
    ('wedding', 'Wedding'),
    ('birthday', 'Birthday'),
    ('corporate', 'Corporate'),
    ('religious', 'Religious'),
    ('social', 'Social Events'),
    ('entertainment', 'Entertainment'),
]

SUBCATEGORIES = {
    'wedding': ['Venue/Hall', 'Haldi', 'Mehendi', 'Reception', 'Catering', 'Photography', 'Decoration', 'Music/DJ', 'Bridal Makeup'],
    'birthday': ['Kids Party', 'Milestone Birthday', 'Surprise Event', 'Catering', 'Decoration', 'Photography', 'Entertainment'],
    'corporate': ['Conference', 'Team Outing', 'Product Launch', 'Award Ceremony', 'Workshop', 'Catering'],
    'religious': ['Naming Ceremony', 'Grihapravesam', 'Pooja Events', 'Temple Events', 'Catering', 'Decoration'],
    'social': ['Engagement', 'Baby Shower', 'Reunion', 'Farewell', 'Catering', 'Photography'],
    'entertainment': ['Concert', 'Stand-up Comedy', 'Cultural Show', 'Exhibition', 'Sports Event'],
}


class Service(models.Model):
    vendor = models.ForeignKey(User, on_delete=models.CASCADE)
    business_name = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=EVENT_CATEGORIES)
    subcategory = models.CharField(max_length=100)
    description = models.TextField()
    city = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    whatsapp = models.CharField(max_length=15, blank=True)
    price_min = models.IntegerField(default=0)
    price_max = models.IntegerField(default=0)
    capacity_min = models.IntegerField(default=0)
    capacity_max = models.IntegerField(default=0)
    image1 = models.ImageField(upload_to='services/', blank=True, null=True)
    image2 = models.ImageField(upload_to='services/', blank=True, null=True)
    image3 = models.ImageField(upload_to='services/', blank=True, null=True)
    video_url = models.URLField(blank=True)
    is_approved = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    views_count = models.IntegerField(default=0)
    unavailable_dates = models.TextField(blank=True, default='[]')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.business_name} - {self.subcategory}"

    def average_rating(self):
        reviews = self.reviews.all()
        if reviews:
            return round(sum(r.rating for r in reviews) / len(reviews), 1)
        return 0

    class Meta:
        ordering = ['-is_featured', '-created_at']


class Review(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='reviews')
    reviewer_name = models.CharField(max_length=100)
    reviewer_email = models.EmailField()
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    title = models.CharField(max_length=200)
    story = models.TextField()
    event_type = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='reviews/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.reviewer_name} - {self.service.business_name}"


class Enquiry(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='enquiries')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    event_date = models.DateField(null=True, blank=True)
    guest_count = models.IntegerField(default=0)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Enquiry from {self.name} for {self.service.business_name}"

    class Meta:
        ordering = ['-created_at']
