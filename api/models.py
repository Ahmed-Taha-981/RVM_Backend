from django.db import models
from django.contrib.auth.models import AbstractUser
from decimal import Decimal


class User(AbstractUser):
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    
    def __str__(self):
        return self.username
    
    def summary(self):
        user_deposits = self.deposits.all()
        
        total_weight = Decimal('0.00')
        total_points = 0
        deposit_count = 0
        last_deposit_date = None
        
        for deposit in user_deposits:
            total_weight = total_weight + deposit.weight
            total_points = total_points + deposit.points_earned
            deposit_count = deposit_count + 1
            
            if last_deposit_date is None or deposit.created_at > last_deposit_date:
                last_deposit_date = deposit.created_at
        
        summary_data = {
            'username': self.username,
            'total_weight_recycled': float(total_weight),
            'total_points_earned': total_points,
            'deposit_count': deposit_count,
            'last_deposit': last_deposit_date
        }
        
        return summary_data


class RVM(models.Model):
    machine_id = models.CharField(max_length=50, unique=True)
    location = models.CharField(max_length=200)
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive')
    ]
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active'
    )
    
    def __str__(self):
        return f"RVM {self.machine_id} - {self.location}"


class Deposit(models.Model):
    MATERIAL_CHOICES = [
        ('plastic', 'Plastic'),
        ('metal', 'Metal'),
        ('glass', 'Glass'),
    ]
    
    MATERIAL_POINTS = {
        'plastic': 1,
        'metal': 3,
        'glass': 2,
    }
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='deposits')
    rvm = models.ForeignKey(RVM, on_delete=models.CASCADE, related_name='deposits')
    material_type = models.CharField(max_length=10, choices=MATERIAL_CHOICES)
    weight = models.DecimalField(max_digits=8, decimal_places=2)
    points_earned = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        if not self.points_earned:
            weight_float = float(self.weight)
            points_per_kg = self.MATERIAL_POINTS[self.material_type]
            calculated_points = int(weight_float * points_per_kg)
            self.points_earned = calculated_points
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Deposit {self.id} - {self.material_type} ({self.weight}kg) by {self.user.username}"


class RewardWallet(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='reward_wallet')
    current_balance = models.PositiveIntegerField(default=0)
    
    def __str__(self):
        return f"Wallet of {self.user.username} - Balance: {self.current_balance} points"
