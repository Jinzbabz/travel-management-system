from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.db.models import Q
from datetime import datetime

from .models import Package, Booking, UserProfile
from .forms import SignUpForm, LoginForm, BookingForm, PackageForm, AdminLoginForm


# ==================== Home and Authentication Views ====================

def home(request):
    """Home page with featured packages"""
    packages = Package.objects.filter(available=True)[:6]
    context = {
        'packages': packages,
        'total_packages': Package.objects.filter(available=True).count(),
        'total_bookings': Booking.objects.filter(status='confirmed').count(),
    }
    return render(request, 'travel/home.html', context)


def signup(request):
    """User signup page"""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome!')
            return redirect('dashboard')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = SignUpForm()

    return render(request, 'travel/signup.html', {'form': form})


def user_login(request):
    """User login page"""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            try:
                user = User.objects.get(email=email)
                user = authenticate(request, username=user.username, password=password)
                
                if user is not None:
                    login(request, user)
                    messages.success(request, 'Logged in successfully!')
                    return redirect('dashboard')
                else:
                    messages.error(request, 'Invalid credentials.')
            except User.DoesNotExist:
                messages.error(request, 'No account found with this email.')
    else:
        form = LoginForm()

    return render(request, 'travel/login.html', {'form': form})


def admin_login(request):
    """Admin login page"""
    if request.user.is_authenticated and request.user.profile.is_admin:
        return redirect('admin_dashboard')

    if request.method == 'POST':
        form = AdminLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            try:
                user = User.objects.get(email=email)
                user = authenticate(request, username=user.username, password=password)
                
                if user is not None and user.profile.is_admin:
                    login(request, user)
                    messages.success(request, 'Admin logged in successfully!')
                    return redirect('admin_dashboard')
                else:
                    messages.error(request, 'Invalid admin credentials.')
            except User.DoesNotExist:
                messages.error(request, 'No admin account found with this email.')
    else:
        form = AdminLoginForm()

    return render(request, 'travel/admin_login.html', {'form': form})


@login_required(login_url='login')
def user_logout(request):
    """User logout"""
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('home')


# ==================== User Dashboard Views ====================

def is_user(user):
    """Check if user is a regular user (not admin)"""
    return user.is_authenticated and not user.profile.is_admin


@login_required(login_url='login')
@user_passes_test(is_user, login_url='home')
def user_dashboard(request):
    """User dashboard - view packages and bookings"""
    packages = Package.objects.filter(available=True)
    bookings = Booking.objects.filter(user=request.user)
    
    context = {
        'packages': packages,
        'bookings': bookings,
        'pending_bookings': bookings.filter(status='pending').count(),
        'confirmed_bookings': bookings.filter(status='confirmed').count(),
        'total_spent': sum(b.total_price for b in bookings.filter(status='confirmed')),
    }
    return render(request, 'travel/dashboard.html', context)


@login_required(login_url='login')
@user_passes_test(is_user, login_url='home')
def book_package(request, package_id):
    """Book a package"""
    package = get_object_or_404(Package, id=package_id, available=True)

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.package = package
            booking.save()
            messages.success(request, f'Successfully booked {package.name}! Your booking is pending confirmation.')
            return redirect('booking_detail', booking_id=booking.id)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = BookingForm()

    context = {'package': package, 'form': form}
    return render(request, 'travel/book_package.html', context)


@login_required(login_url='login')
@user_passes_test(is_user, login_url='home')
def booking_detail(request, booking_id):
    """View booking details"""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    return render(request, 'travel/booking_detail.html', {'booking': booking})


@login_required(login_url='login')
@user_passes_test(is_user, login_url='home')
def cancel_booking(request, booking_id):
    """Cancel a booking"""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if booking.status in ['pending', 'confirmed']:
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled successfully.')
    else:
        messages.error(request, 'Cannot cancel this booking.')
    
    return redirect('booking_detail', booking_id=booking_id)


@login_required(login_url='login')
@user_passes_test(is_user, login_url='home')
def my_bookings(request):
    """View all user bookings"""
    bookings = Booking.objects.filter(user=request.user)
    
    # Filtering
    status = request.GET.get('status')
    if status:
        bookings = bookings.filter(status=status)
    
    # Sorting
    sort_by = request.GET.get('sort', '-booking_date')
    bookings = bookings.order_by(sort_by)

    context = {
        'bookings': bookings,
        'status_filter': status,
    }
    return render(request, 'travel/my_bookings.html', context)


@login_required(login_url='login')
@user_passes_test(is_user, login_url='home')
def packages_list(request):
    """View all available packages"""
    packages = Package.objects.filter(available=True)
    
    # Search
    query = request.GET.get('q')
    if query:
        packages = packages.filter(
            Q(name__icontains=query) |
            Q(destination__icontains=query) |
            Q(description__icontains=query)
        )
    
    # Filtering by price
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        packages = packages.filter(price__gte=min_price)
    if max_price:
        packages = packages.filter(price__lte=max_price)
    
    # Duration filter
    duration = request.GET.get('duration')
    if duration:
        packages = packages.filter(duration=duration)

    context = {
        'packages': packages,
        'query': query,
        'min_price': min_price,
        'max_price': max_price,
        'duration': duration,
    }
    return render(request, 'travel/packages_list.html', context)


# ==================== Admin Views ====================

def is_admin(user):
    """Check if user is an admin"""
    return user.is_authenticated and user.profile.is_admin


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def admin_dashboard(request):
    """Admin dashboard"""
    packages = Package.objects.all()
    bookings = Booking.objects.all()
    users = User.objects.all()

    context = {
        'total_packages': packages.count(),
        'total_bookings': bookings.count(),
        'total_users': users.count(),
        'pending_bookings': bookings.filter(status='pending').count(),
        'confirmed_bookings': bookings.filter(status='confirmed').count(),
        'recent_bookings': bookings[:5],
        'total_revenue': sum(b.total_price for b in bookings.filter(status='confirmed')),
    }
    return render(request, 'travel/admin_dashboard.html', context)


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def manage_packages(request):
    """List and manage packages"""
    packages = Package.objects.all()

    context = {'packages': packages}
    return render(request, 'travel/manage_packages.html', context)


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def add_package(request):
    """Add new package"""
    if request.method == 'POST':
        form = PackageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Package added successfully!')
            return redirect('manage_packages')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = PackageForm()

    return render(request, 'travel/add_package.html', {'form': form})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def edit_package(request, package_id):
    """Edit package"""
    package = get_object_or_404(Package, id=package_id)

    if request.method == 'POST':
        form = PackageForm(request.POST, request.FILES, instance=package)
        if form.is_valid():
            form.save()
            messages.success(request, 'Package updated successfully!')
            return redirect('manage_packages')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = PackageForm(instance=package)

    return render(request, 'travel/edit_package.html', {'form': form, 'package': package})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def delete_package(request, package_id):
    """Delete package"""
    package = get_object_or_404(Package, id=package_id)

    if request.method == 'POST':
        package.delete()
        messages.success(request, 'Package deleted successfully!')
        return redirect('manage_packages')

    return render(request, 'travel/delete_package.html', {'package': package})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def manage_bookings(request):
    """View and manage all bookings"""
    bookings = Booking.objects.all()

    # Filter by status
    status = request.GET.get('status')
    if status:
        bookings = bookings.filter(status=status)

    # Search by user
    search = request.GET.get('q')
    if search:
        bookings = bookings.filter(
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search) |
            Q(user__email__icontains=search)
        )

    context = {
        'bookings': bookings,
        'status_filter': status,
        'search_query': search,
    }
    return render(request, 'travel/manage_bookings.html', context)


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def update_booking_status(request, booking_id):
    """Update booking status"""
    booking = get_object_or_404(Booking, id=booking_id)

    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Booking._meta.get_field('status').choices):
            booking.status = new_status
            booking.save()
            messages.success(request, f'Booking status updated to {new_status}.')
        else:
            messages.error(request, 'Invalid status.')

        return redirect('manage_bookings')

    return render(request, 'travel/update_booking.html', {'booking': booking})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def view_booking_detail(request, booking_id):
    """View booking details (admin)"""
    booking = get_object_or_404(Booking, id=booking_id)
    return render(request, 'travel/admin_booking_detail.html', {'booking': booking})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def manage_users(request):
    """View and manage users"""
    users = User.objects.all().prefetch_related('profile', 'bookings')

    # Search
    search = request.GET.get('q')
    if search:
        users = users.filter(
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(email__icontains=search)
        )

    # Calculate total spent for each user
    users_list = []
    for user in users:
        total_spent = sum(b.total_price for b in user.bookings.filter(status='confirmed'))
        users_list.append({
            'user': user,
            'total_spent': total_spent
        })

    context = {
        'users': users_list,
        'search_query': search,
    }
    return render(request, 'travel/manage_users.html', context)


# ==================== API Endpoints ====================

@login_required(login_url='login')
@require_http_methods(["GET"])
def get_package_details(request, package_id):
    """Get package details as JSON"""
    try:
        package = Package.objects.get(id=package_id)
        return JsonResponse({
            'id': package.id,
            'name': package.name,
            'description': package.description,
            'price': str(package.price),
            'duration': package.duration,
            'destination': package.destination,
            'available': package.available,
        })
    except Package.DoesNotExist:
        return JsonResponse({'error': 'Package not found'}, status=404)


@login_required(login_url='login')
@user_passes_test(is_user)
@require_http_methods(["GET"])
def booking_summary(request):
    """Get booking summary as JSON"""
    bookings = Booking.objects.filter(user=request.user)
    return JsonResponse({
        'total_bookings': bookings.count(),
        'pending': bookings.filter(status='pending').count(),
        'confirmed': bookings.filter(status='confirmed').count(),
        'cancelled': bookings.filter(status='cancelled').count(),
        'completed': bookings.filter(status='completed').count(),
        'total_spent': float(sum(b.total_price for b in bookings.filter(status='confirmed'))),
    })


@login_required(login_url='admin_login')
@user_passes_test(is_admin)
@require_http_methods(["GET"])
def admin_stats(request):
    """Get admin statistics as JSON"""
    return JsonResponse({
        'total_users': User.objects.count(),
        'total_packages': Package.objects.count(),
        'total_bookings': Booking.objects.count(),
        'pending_bookings': Booking.objects.filter(status='pending').count(),
        'confirmed_bookings': Booking.objects.filter(status='confirmed').count(),
        'total_revenue': float(sum(b.total_price for b in Booking.objects.filter(status='confirmed'))),
    })

