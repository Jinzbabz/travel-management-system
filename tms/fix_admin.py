"""
Fix admin user permissions
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tms.settings')
django.setup()

from django.contrib.auth.models import User

# Update admin user with proper permissions
admin_user = User.objects.get(username='admin')
admin_user.is_staff = True
admin_user.is_superuser = True
admin_user.save()

print("✓ Admin user permissions updated!")
print(f"  is_staff: {admin_user.is_staff}")
print(f"  is_superuser: {admin_user.is_superuser}")
