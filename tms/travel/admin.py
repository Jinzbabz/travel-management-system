from django.contrib import admin
from .models import Package, UserProfile, Booking


@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'price', 'duration', 'available', 'created_at')
    list_filter = ('available', 'created_at')
    search_fields = ('name', 'destination', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Package Information', {
            'fields': ('name', 'destination', 'description')
        }),
        ('Pricing & Duration', {
            'fields': ('price', 'duration')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Status', {
            'fields': ('available',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'is_admin')
    list_filter = ('is_admin',)
    search_fields = ('user__username', 'user__email', 'phone')
    fieldsets = (
        ('User', {
            'fields': ('user',)
        }),
        ('Contact Information', {
            'fields': ('phone',)
        }),
        ('Permissions', {
            'fields': ('is_admin',)
        }),
    )


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'package', 'status', 'travel_date', 'number_of_travelers', 'total_price', 'booking_date')
    list_filter = ('status', 'booking_date', 'travel_date')
    search_fields = ('user__username', 'user__email', 'package__name')
    readonly_fields = ('booking_date', 'updated_at', 'total_price')
    fieldsets = (
        ('Booking Information', {
            'fields': ('user', 'package')
        }),
        ('Travel Details', {
            'fields': ('travel_date', 'number_of_travelers', 'special_requests')
        }),
        ('Price', {
            'fields': ('total_price',)
        }),
        ('Status', {
            'fields': ('status',)
        }),
        ('Timestamps', {
            'fields': ('booking_date', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

