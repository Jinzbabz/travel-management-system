from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # User Authentication
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    # Admin Authentication
    path('admin-login/', views.admin_login, name='admin_login'),

    # User Dashboard
    path('dashboard/', views.user_dashboard, name='dashboard'),
    path('packages/', views.packages_list, name='packages_list'),
    path('package/<int:package_id>/book/', views.book_package, name='book_package'),
    path('booking/<int:booking_id>/', views.booking_detail, name='booking_detail'),
    path('booking/<int:booking_id>/cancel/', views.cancel_booking, name='cancel_booking'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),

    # Admin Dashboard
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),

    # Admin Packages Management
    path('admin/packages/', views.manage_packages, name='manage_packages'),
    path('admin/package/add/', views.add_package, name='add_package'),
    path('admin/package/<int:package_id>/edit/', views.edit_package, name='edit_package'),
    path('admin/package/<int:package_id>/delete/', views.delete_package, name='delete_package'),

    # Admin Bookings Management
    path('admin/bookings/', views.manage_bookings, name='manage_bookings'),
    path('admin/booking/<int:booking_id>/detail/', views.view_booking_detail, name='admin_booking_detail'),
    path('admin/booking/<int:booking_id>/update/', views.update_booking_status, name='update_booking_status'),

    # Admin Users Management
    path('admin/users/', views.manage_users, name='manage_users'),

    # API Endpoints
    path('api/package/<int:package_id>/', views.get_package_details, name='api_package_detail'),
    path('api/booking-summary/', views.booking_summary, name='api_booking_summary'),
    path('api/admin-stats/', views.admin_stats, name='api_admin_stats'),
]
