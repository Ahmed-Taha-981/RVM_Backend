from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User, RVM, Deposit, RewardWallet


class UserRegistrationSerializer(serializers.ModelSerializer):
    # password fields for registration
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password_confirm', 'phone_number')
    
    def validate(self, attrs):
        # check if passwords match
        password1 = attrs['password']
        password2 = attrs['password_confirm']
        
        if password1 != password2:
            raise serializers.ValidationError("the passwords dont match")
        
        return attrs
    
    def create(self, validated_data):
        # remove password confirm from data
        validated_data.pop('password_confirm')
        
        # create the user
        new_user = User.objects.create_user(**validated_data)
        
        # create reward wallet for the user
        RewardWallet.objects.create(user=new_user)
        
        return new_user


class UserLoginSerializer(serializers.Serializer):
    # fields for login
    username = serializers.CharField()
    password = serializers.CharField()
    
    def validate(self, attrs):
        # get username and password from data
        username_value = attrs.get('username')
        password_value = attrs.get('password')
        
        # check if both fields are provided
        if username_value and password_value:
            # try to authenticate user
            authenticated_user = authenticate(username=username_value, password=password_value)
            
            if not authenticated_user:
                raise serializers.ValidationError('wrong credentials')
            
            # add user to attrs
            attrs['user'] = authenticated_user
        else:
            raise serializers.ValidationError('both username and password need to be entered')
        
        return attrs


class UserSerializer(serializers.ModelSerializer):
    # serializer for user profile
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'phone_number')


class UserSummarySerializer(serializers.ModelSerializer):
    # serializer for user summary with custom field
    summary = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ('id', 'username', 'summary')
    
    def get_summary(self, obj):
        # call the summary method on user object
        return obj.summary()


class RVMSerializer(serializers.ModelSerializer):
    # serializer for RVM model
    class Meta:
        model = RVM
        fields = ('machine_id', 'location', 'status')


class DepositSerializer(serializers.ModelSerializer):
    # custom fields for deposit display
    user = serializers.ReadOnlyField(source='user.username')
    rvm_location = serializers.ReadOnlyField(source='rvm.location')
    material_type_display = serializers.ReadOnlyField(source='get_material_type_display')
    
    class Meta:
        model = Deposit
        fields = (
            'id', 'user', 'rvm', 'rvm_location', 'material_type', 
            'material_type_display', 'weight', 'points_earned', 'created_at'
        )
        read_only_fields = ('id', 'user', 'points_earned', 'created_at')
    
    def validate_weight(self, value):
        # check if weight is positive
        if value <= 0:
            raise serializers.ValidationError("Weight has to be a positive number")
        return value
    
    def validate_rvm(self, value):
        # check if RVM is active
        if value.status != 'active':
            raise serializers.ValidationError("RVM isn't active at the moment")
        return value


class DepositCreateSerializer(serializers.ModelSerializer):
    # serializer for creating deposits
    class Meta:
        model = Deposit
        fields = ('rvm', 'material_type', 'weight')
    
    def validate_weight(self, value):
        # check if weight is positive
        if value <= 0:
            raise serializers.ValidationError("Weight needs to be a positive number")
        return value
    
    def validate_rvm(self, value):
        # check if RVM is active
        if value.status != 'active':
            raise serializers.ValidationError("RVM isn't active at the moment")
        return value


class RewardWalletSerializer(serializers.ModelSerializer):
    # serializer for reward wallet
    user = serializers.ReadOnlyField(source='user.username')
    
    class Meta:
        model = RewardWallet
        fields = ('user', 'current_balance')
        read_only_fields = ('user',)

