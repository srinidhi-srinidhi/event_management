from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Service, Review, Enquiry, SUBCATEGORIES


class VendorRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    business_name = forms.CharField(max_length=200)
    phone = forms.CharField(max_length=15)

    class Meta:
        model = User
        fields = ['username', 'email', 'business_name', 'phone', 'password1', 'password2']


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        exclude = ['vendor', 'is_approved', 'is_featured', 'views_count', 'unavailable_dates', 'created_at', 'updated_at']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'address': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['subcategory'].widget = forms.Select(choices=[('', 'Select subcategory first')])


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        exclude = ['service', 'created_at']


class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        exclude = ['service', 'is_read', 'created_at']
        widgets = {
            'event_date': forms.DateInput(attrs={'type': 'date'}),
            'message': forms.Textarea(attrs={'rows': 3}),
        }
