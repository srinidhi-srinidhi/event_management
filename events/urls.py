from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('browse/', views.browse, name='browse'),
    path('service/<int:pk>/', views.service_detail, name='service_detail'),
    path('api/subcategories/', views.get_subcategories, name='get_subcategories'),
    path('vendor/register/', views.vendor_register, name='vendor_register'),
    path('vendor/login/', views.vendor_login, name='vendor_login'),
    path('vendor/logout/', views.vendor_logout, name='vendor_logout'),
    path('vendor/add-service/', views.add_service, name='add_service'),
    path('vendor/my-listings/', views.my_listings, name='my_listings'),
    path('vendor/edit/<int:pk>/', views.edit_service, name='edit_service'),
    path('vendor/delete/<int:pk>/', views.delete_service, name='delete_service'),
    path('vendor/enquiries/', views.my_enquiries, name='my_enquiries'),
    path('budget-planner/', views.budget_planner, name='budget_planner'),
    path('ai-recommender/', views.ai_recommender, name='ai_recommender'),
    path('event-stories/', views.event_stories, name='event_stories'),
]
