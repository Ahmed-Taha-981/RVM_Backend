from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User, RVM, Deposit, RewardWallet
from .serializers import (
    UserRegistrationSerializer, UserLoginSerializer, UserSerializer,
    UserSummarySerializer, RVMSerializer, DepositSerializer, RewardWalletSerializer
)


class UserRegistrationView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            new_user = serializer.save()
            return Response(UserSerializer(new_user).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserLoginView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        
        if serializer.is_valid():
            user_obj = serializer.validated_data['user']
            
            refresh_token = RefreshToken.for_user(user_obj)
            access_token = refresh_token.access_token
            
            response_data = {
                'refresh': str(refresh_token),
                'access': str(access_token),
                'user': UserSerializer(user_obj).data
            }
            
            return Response(response_data)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT'])
@permission_classes([IsAuthenticated])
def user_profile_view(request):
    if request.method == 'GET':
        serializer = UserSerializer(request.user)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_summary_view(request):
    serializer = UserSummarySerializer(request.user)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def rvm_list_view(request):
    active_rvms = RVM.objects.filter(status='active')
    serializer = RVMSerializer(active_rvms, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def deposit_create_view(request):
    serializer = DepositSerializer(data=request.data)
    if serializer.is_valid():
        current_user = request.user
        new_deposit = serializer.save(user=current_user)
        
        try:
            user_wallet = RewardWallet.objects.get(user=current_user)
        except RewardWallet.DoesNotExist:
            user_wallet = RewardWallet.objects.create(user=current_user)
        
        user_wallet.current_balance = user_wallet.current_balance + new_deposit.points_earned
        user_wallet.save()
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_deposits_view(request):
    current_user = request.user
    user_deposits = Deposit.objects.filter(user=current_user).order_by('-created_at')
    serializer = DepositSerializer(user_deposits, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def reward_wallet_view(request):
    current_user = request.user
    
    try:
        user_wallet = RewardWallet.objects.get(user=current_user)
    except RewardWallet.DoesNotExist:
        user_wallet = RewardWallet.objects.create(user=current_user)
    
    serializer = RewardWalletSerializer(user_wallet)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def material_types_view(request):
    material_types_list = [
        {'type': 'plastic', 'name': 'Plastic', 'points_per_kg': 1},
        {'type': 'metal', 'name': 'Metal', 'points_per_kg': 3},
        {'type': 'glass', 'name': 'Glass', 'points_per_kg': 2},
    ]
    
    response_data = {
        'material_types': material_types_list
    }
    
    return Response(response_data)


@api_view(['GET'])
@permission_classes([AllowAny])
def api_info_view(request):
    api_name = 'RVM Recycling Rewards API'
    api_version = '1.0.0'
    api_description = 'Simple and secure Recycling Vending Machine (RVM) platform API'
    
    auth_endpoints = {
        'register': 'POST /api/register/',
        'login': 'POST /api/login/',
        'token_refresh': 'POST /api/token/refresh/',
    }
    
    user_endpoints = {
        'profile': 'GET /api/profile/',
        'summary': 'GET /api/summary/',
        'wallet': 'GET /api/wallet/',
    }
    
    recycling_endpoints = {
        'deposits': 'POST /api/deposits/',
        'user_deposits': 'GET /api/user-deposits/',
        'rvms': 'GET /api/rvms/',
        'material_types': 'GET /api/material-types/',
    }
    
    response_data = {
        'name': api_name,
        'version': api_version,
        'description': api_description,
        'endpoints': {
            'authentication': auth_endpoints,
            'user': user_endpoints,
            'recycling': recycling_endpoints,
        }
    }
    
    return Response(response_data)
