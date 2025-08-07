from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.api_info_view, name='api-info'),
    path('register/', views.UserRegistrationView.as_view(), name='user-register'),
    path('login/', views.UserLoginView.as_view(), name='user-login'),
    path('profile/', views.user_profile_view, name='user-profile'),
    path('summary/', views.user_summary_view, name='user-summary'),
    path('wallet/', views.reward_wallet_view, name='reward-wallet'),
    path('deposits/', views.deposit_create_view, name='deposit-create'),
    path('user-deposits/', views.user_deposits_view, name='user-deposits'),
    path('rvms/', views.rvm_list_view, name='rvm-list'),
    path('material-types/', views.material_types_view, name='material-types'),
]
