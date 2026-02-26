"""
Setup script to create initial data for the Travel Management System
"""
import os
import django
from decimal import Decimal
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tms.settings')
django.setup()

from django.contrib.auth.models import User
from travel.models import Package, UserProfile

# Create admin user
print("Creating admin user...")
if not User.objects.filter(username='admin').exists():
    admin_user = User.objects.create_user(
        username='admin',
        email='admin@example.com',
        password='Admin@123456',
        first_name='Admin',
        last_name='User'
    )
    UserProfile.objects.create(
        user=admin_user,
        phone='+1-800-000-0000',
        is_admin=True
    )
    print(f"✓ Admin user created: admin@example.com")
else:
    print("✓ Admin user already exists")

# Create test user
print("\nCreating test user...")
if not User.objects.filter(username='testuser').exists():
    test_user = User.objects.create_user(
        username='testuser',
        email='user@example.com',
        password='User@123456',
        first_name='John',
        last_name='Doe'
    )
    UserProfile.objects.create(
        user=test_user,
        phone='+1-800-111-1111',
        is_admin=False
    )
    print(f"✓ Test user created: user@example.com")
else:
    print("✓ Test user already exists")

# Create sample packages
print("\nCreating sample packages...")
packages_data = [
    {
        'name': 'Paris City Tour',
        'destination': 'Paris, France',
        'description': 'Experience the magic of Paris with visits to the Eiffel Tower, Louvre Museum, Notre-Dame, and charming cafes along the Seine.',
        'price': Decimal('1299.99'),
        'duration': 5,
        'available': True
    },
    {
        'name': 'Tokyo Adventure',
        'destination': 'Tokyo, Japan',
        'description': 'Discover the vibrant culture of Tokyo with temples, gardens, shopping districts, and authentic Japanese cuisine.',
        'price': Decimal('1599.99'),
        'duration': 7,
        'available': True
    },
    {
        'name': 'New York Explorer',
        'destination': 'New York, USA',
        'description': 'Explore the city that never sleeps! Times Square, Statue of Liberty, Broadway shows, and world-class museums.',
        'price': Decimal('999.99'),
        'duration': 4,
        'available': True
    },
    {
        'name': 'Dubai Luxury Escape',
        'destination': 'Dubai, UAE',
        'description': 'Experience luxury in Dubai with visits to Burj Khalifa, Palm Jumeirah, desert safaris, and luxurious shopping.',
        'price': Decimal('1799.99'),
        'duration': 5,
        'available': True
    },
    {
        'name': 'Bali Beach Paradise',
        'destination': 'Bali, Indonesia',
        'description': 'Relax on beautiful beaches, explore temples, enjoy water sports, and experience traditional Balinese culture.',
        'price': Decimal('899.99'),
        'duration': 6,
        'available': True
    },
    {
        'name': 'Rome Historical Tour',
        'destination': 'Rome, Italy',
        'description': 'Walk through history visiting the Colosseum, Vatican City, Roman Forum, and tasting authentic Italian cuisine.',
        'price': Decimal('1199.99'),
        'duration': 5,
        'available': True
    },
    {
        'name': 'Bangkok Experience',
        'destination': 'Bangkok, Thailand',
        'description': 'Explore Bangkok\'s temples, floating markets, street food, and bustling nightlife.',
        'price': Decimal('749.99'),
        'duration': 4,
        'available': True
    },
    {
        'name': 'London Grand Tour',
        'destination': 'London, UK',
        'description': 'Discover London with Big Ben, Tower of London, museums, and iconic red buses.',
        'price': Decimal('1099.99'),
        'duration': 5,
        'available': True
    },
]

created_count = 0
for pkg_data in packages_data:
    if not Package.objects.filter(name=pkg_data['name']).exists():
        Package.objects.create(**pkg_data)
        created_count += 1

print(f"✓ Created {created_count} new packages")
print(f"✓ Total packages: {Package.objects.count()}")

print("\n" + "="*60)
print("Setup Complete! ✓")
print("="*60)
print("\nAdmin Credentials:")
print("  Email: admin@example.com")
print("  Password: Admin@123456")
print("\nTest User Credentials:")
print("  Email: user@example.com")
print("  Password: User@123456")
print("\nYour Travel Management System is ready to use!")
