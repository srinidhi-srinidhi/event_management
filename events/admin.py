from django.contrib import admin
from .models import Service, Review, Enquiry

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['business_name', 'category', 'subcategory', 'city', 'is_approved', 'is_featured', 'views_count']
    list_filter = ['category', 'is_approved', 'is_featured']
    list_editable = ['is_approved', 'is_featured']
    search_fields = ['business_name', 'city']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['reviewer_name', 'service', 'rating', 'created_at']

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'service', 'phone', 'is_read', 'created_at']
    list_filter = ['is_read']
