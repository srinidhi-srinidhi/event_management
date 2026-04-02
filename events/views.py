import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q, Avg
from .models import Service, Review, Enquiry, EVENT_CATEGORIES, SUBCATEGORIES
from .forms import VendorRegisterForm, ServiceForm, ReviewForm, EnquiryForm


def home(request):
    featured = Service.objects.filter(is_approved=True, is_featured=True)[:6]
    recent = Service.objects.filter(is_approved=True)[:8]
    categories = EVENT_CATEGORIES
    cities = Service.objects.filter(is_approved=True).values_list('city', flat=True).distinct()
    reviews = Review.objects.select_related('service').order_by('-created_at')[:6]
    labels = [
    "Wedding", "Haldi", "Mehendi", "Reception",
    "Birthday", "Corporate", "Conference", "Pooja",
    "Engagement", "Baby Shower", "Catering",
    "Photography", "Decoration", "Music", "Venue"
]
    return render(request, 'events/home.html', {
        'featured': featured,
        'recent': recent,
        'categories': categories,
        'cities': cities,
        'reviews': reviews,
        'labels': labels,   # ✅ ADD THIS LINE
    })


def browse(request):
    category = request.GET.get('category', '')
    subcategory = request.GET.get('subcategory', '')
    city = request.GET.get('city', '')
    budget = request.GET.get('budget', '')
    search = request.GET.get('search', '')

    services = Service.objects.filter(is_approved=True)

    if category:
        services = services.filter(category=category)
    if subcategory:
        services = services.filter(subcategory=subcategory)
    if city:
        services = services.filter(city__icontains=city)
    if budget:
        services = services.filter(price_min__lte=int(budget))
    if search:
        services = services.filter(
            Q(business_name__icontains=search) |
            Q(description__icontains=search) |
            Q(city__icontains=search)
        )

    subcats = SUBCATEGORIES.get(category, []) if category else []
    cities = Service.objects.filter(is_approved=True).values_list('city', flat=True).distinct()

    return render(request, 'events/browse.html', {
        'services': services,
        'categories': EVENT_CATEGORIES,
        'subcategories': subcats,
        'selected_category': category,
        'selected_subcategory': subcategory,
        'selected_city': city,
        'cities': cities,
        'subcategories_all': json.dumps(SUBCATEGORIES),
    })


def service_detail(request, pk):
    service = get_object_or_404(Service, pk=pk, is_approved=True)
    service.views_count += 1
    service.save(update_fields=['views_count'])
    reviews = service.reviews.all()
    enquiry_form = EnquiryForm()
    review_form = ReviewForm()

    if request.method == 'POST':
        if 'enquiry_submit' in request.POST:
            enquiry_form = EnquiryForm(request.POST)
            if enquiry_form.is_valid():
                e = enquiry_form.save(commit=False)
                e.service = service
                e.save()
                messages.success(request, 'Your enquiry has been sent!')
                return redirect('service_detail', pk=pk)
        elif 'review_submit' in request.POST:
            review_form = ReviewForm(request.POST, request.FILES)
            if review_form.is_valid():
                r = review_form.save(commit=False)
                r.service = service
                r.save()
                messages.success(request, 'Thank you for your review!')
                return redirect('service_detail', pk=pk)

    return render(request, 'events/service_detail.html', {
        'service': service,
        'reviews': reviews,
        'enquiry_form': enquiry_form,
        'review_form': review_form,
        'avg_rating': service.average_rating(),
    })


def get_subcategories(request):
    category = request.GET.get('category', '')
    subs = SUBCATEGORIES.get(category, [])
    return JsonResponse({'subcategories': subs})


def vendor_register(request):
    if request.method == 'POST':
        form = VendorRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            user.first_name = form.cleaned_data['business_name']
            user.save()
            login(request, user)
            messages.success(request, 'Account created! Now add your service.')
            return redirect('add_service')
    else:
        form = VendorRegisterForm()
    return render(request, 'events/vendor_register.html', {'form': form})


def vendor_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('my_listings')
    else:
        form = AuthenticationForm()
    return render(request, 'events/vendor_login.html', {'form': form})


def vendor_logout(request):
    logout(request)
    return redirect('home')


@login_required
def add_service(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST, request.FILES)
        if form.is_valid():
            service = form.save(commit=False)
            service.vendor = request.user
            service.save()
            messages.success(request, 'Service listed successfully!')
            return redirect('my_listings')
    else:
        form = ServiceForm()
    return render(request, 'events/add_service.html', {
        'form': form,
        'categories': EVENT_CATEGORIES,
        'subcategories_all': json.dumps(SUBCATEGORIES),
    })


@login_required
def my_listings(request):
    services = Service.objects.filter(vendor=request.user)
    total_views = sum(s.views_count for s in services)
    total_enquiries = sum(s.enquiries.count() for s in services)
    return render(request, 'events/my_listings.html', {
        'services': services,
        'total_views': total_views,
        'total_enquiries': total_enquiries,
    })


@login_required
def edit_service(request, pk):
    service = get_object_or_404(Service, pk=pk, vendor=request.user)
    if request.method == 'POST':
        form = ServiceForm(request.POST, request.FILES, instance=service)
        if form.is_valid():
            form.save()
            messages.success(request, 'Service updated!')
            return redirect('my_listings')
    else:
        form = ServiceForm(instance=service)
    return render(request, 'events/add_service.html', {
        'form': form,
        'categories': EVENT_CATEGORIES,
        'subcategories_all': json.dumps(SUBCATEGORIES),
        'edit_mode': True,
        'service': service,
    })


@login_required
def delete_service(request, pk):
    service = get_object_or_404(Service, pk=pk, vendor=request.user)
    if request.method == 'POST':
        service.delete()
        messages.success(request, 'Service deleted.')
    return redirect('my_listings')


@login_required
def my_enquiries(request):
    services = Service.objects.filter(vendor=request.user)
    enquiries = Enquiry.objects.filter(service__in=services)
    enquiries.filter(is_read=False).update(is_read=True)
    return render(request, 'events/my_enquiries.html', {'enquiries': enquiries})


def budget_planner(request):
    return render(request, 'events/budget_planner.html')


def ai_recommender(request):
    return render(request, 'events/ai_recommender.html')


def event_stories(request):
    reviews = Review.objects.select_related('service').order_by('-created_at')
    return render(request, 'events/event_stories.html', {'reviews': reviews})
