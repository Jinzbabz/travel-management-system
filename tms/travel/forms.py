from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import UserProfile, Booking, Package
import re


class SignUpForm(UserCreationForm):
    """User signup form with email, name, and phone"""
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=50, required=True)
    last_name = forms.CharField(max_length=50, required=True)
    phone = forms.CharField(max_length=15, required=True)

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'phone', 'password1', 'password2')

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise ValidationError("This email is already registered.")
        return email

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if not re.match(r'^[0-9\-\+\(\) ]{7,15}$', phone):
            raise ValidationError("Please enter a valid phone number.")
        return phone

    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise ValidationError("Passwords don't match.")
        if password1 and len(password1) < 8:
            raise ValidationError("Password must be at least 8 characters long.")
        return password2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data['email'].split('@')[0]
        if commit:
            user.save()
            UserProfile.objects.create(
                user=user,
                phone=self.cleaned_data['phone'],
                is_admin=False
            )
        return user


class LoginForm(forms.Form):
    """Custom login form"""
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)


class BookingForm(forms.ModelForm):
    """Booking form for users"""
    travel_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        help_text="Select your travel start date"
    )

    class Meta:
        model = Booking
        fields = ['travel_date', 'number_of_travelers', 'special_requests']
        widgets = {
            'special_requests': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Any special requests...'}),
        }

    def clean_travel_date(self):
        from datetime import date
        travel_date = self.cleaned_data['travel_date']
        if travel_date < date.today():
            raise ValidationError("Travel date must be in the future.")
        return travel_date

    def clean_number_of_travelers(self):
        num = self.cleaned_data['number_of_travelers']
        if num < 1 or num > 100:
            raise ValidationError("Number of travelers must be between 1 and 100.")
        return num


class PackageForm(forms.ModelForm):
    """Form for admin to create/edit packages"""
    class Meta:
        model = Package
        fields = ['name', 'description', 'price', 'duration', 'destination', 'image', 'available']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
        }

    def clean_price(self):
        price = self.cleaned_data['price']
        if price <= 0:
            raise ValidationError("Price must be greater than 0.")
        return price

    def clean_duration(self):
        duration = self.cleaned_data['duration']
        if duration < 1 or duration > 365:
            raise ValidationError("Duration must be between 1 and 365 days.")
        return duration


class AdminLoginForm(forms.Form):
    """Admin login form"""
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
