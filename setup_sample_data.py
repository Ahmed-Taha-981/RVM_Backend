#!/usr/bin/env python
"""
Simple script to set up sample data for RVM API
Run this after setting up the database with migrations
"""

import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rvm_api.settings')
django.setup()

from api.models import User, RVM, RewardWallet

def setup_sample_data():
    print("Setting up sample data for RVM API...")
    
    # Create admin user if it doesn't exist
    admin_user = User.objects.filter(username='admin').first()
    if not admin_user:
        admin_user = User.objects.create_superuser(
            username='admin', 
            email='admin@dropme.com', 
            password='admin123'
        )
        print(f"Created admin user: {admin_user.username}")
    else:
        print(f"Admin user already exists: {admin_user.username}")
    
    # Create test user if it doesn't exist
    test_user = User.objects.filter(username='testuser').first()
    if not test_user:
        test_user = User.objects.create_user(
            username='testuser',
            email='test@dropme.com',
            password='test123',
            phone_number='+201234567890'
        )
        # Create reward wallet for test user
        RewardWallet.objects.create(user=test_user)
        print(f"Created test user: {test_user.username}")
    else:
        print(f"Test user already exists: {test_user.username}")
    
    # Create sample RVMs
    rvm_data = [
        {
            'machine_id': 'RVM-001',
            'location': 'Cairo Mall - Ground Floor',
            'status': 'active'
        },
        {
            'machine_id': 'RVM-002', 
            'location': 'Alexandria Corniche - Near Library',
            'status': 'active'
        },
        {
            'machine_id': 'RVM-003',
            'location': 'Giza Pyramids - Visitor Center',
            'status': 'active'
        },
        {
            'machine_id': 'RVM-004',
            'location': 'Luxor Temple - Entrance',
            'status': 'inactive'
        },
        {
            'machine_id': 'RVM-005',
            'location': 'Aswan High Dam - Tourist Area',
            'status': 'active'
        },
        {
            'machine_id': 'RVM-006',
            'location': 'Hurghada Marina - Beach Front',
            'status': 'active'
        },
        {
            'machine_id': 'RVM-007',
            'location': 'Sharm El Sheikh - Airport Terminal',
            'status': 'inactive'
        },
        {
            'machine_id': 'RVM-008',
            'location': 'Dahab - Main Street',
            'status': 'active'
        }
    ]
    
    created_rvms = 0
    for rvm_info in rvm_data:
        rvm, created = RVM.objects.get_or_create(
            machine_id=rvm_info['machine_id'],
            defaults=rvm_info
        )
        if created:
            created_rvms += 1
    
    print(f"Created {created_rvms} new RVMs")
    
    # Display summary
    print("\nSystem Summary:")
    print(f"  Users: {User.objects.count()}")
    print(f"  RVMs: {RVM.objects.count()}")
    print(f"  Active RVMs: {RVM.objects.filter(status='active').count()}")
    print(f"  Reward Wallets: {RewardWallet.objects.count()}")
    
    print("\nTest Credentials:")
    print("  Admin: username=admin, password=admin123")
    print("  Test User: username=testuser, password=test123")
    
    print("\nSample data setup complete.")
    print("You can now run: python manage.py runserver")

if __name__ == "__main__":
    setup_sample_data() 