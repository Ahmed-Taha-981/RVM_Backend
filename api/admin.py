from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, RVM, Deposit, RewardWallet


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Recycling Stats', {'fields': ('phone_number',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Recycling Stats', {'fields': ('phone_number',)}),
    )


admin.site.register(RVM)
admin.site.register(Deposit)
admin.site.register(RewardWallet)