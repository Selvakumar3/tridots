from rest_framework import serializers
from django.contrib.auth import authenticate
from apiapp.models import *
from django.conf import settings
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.hashers import check_password
from django.core.exceptions import ObjectDoesNotExist
from django.forms import ValidationError
from django.contrib.auth import password_validation
from django.db.models import Q,Sum,Count,Max,F,Case,When
from django.db.models import Count, Avg, F

# REGISTERATION SERIALIZERS :: 
class Registerserializer(serializers.ModelSerializer):
    mobile_number = serializers.CharField(max_length=10, required=True)
    email_id = serializers.EmailField(required=True)
    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[password_validation.validate_password],
    )
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = [
            "id",
            "mobile_number",
            "email_id",
            "password",
            "password2",
            "username",
            "display_name",
        ]
        extra_kwargs = {"password": {"write_only": True}}

    def validate(self, data):
        if data["mobile_number"]:
            if User.objects.filter(mobile_number=data["mobile_number"]).exists():
                raise serializers.ValidationError(detail="Mobile number is already exists !")
        if data["email_id"]:
            if User.objects.filter(email_id=data["email_id"]).exists():
                raise serializers.ValidationError(detail="Email already exists")

        password1 = data["password"]
        password2 = data["password2"]

        if password1 != password2:
            raise serializers.ValidationError({"password": "Passwords does not match"})
        return data

    def create(self, validated_data):
        user = User.objects.create(
            mobile_number=validated_data["mobile_number"],
            email_id=validated_data["email_id"],
            username = validated_data['username'],
            display_name =validated_data['username'],
        )
        user.set_password(validated_data["password"])
        user.save()
        return user
    
# LOGIN SERIALIZERS ::
class LoginSerializer(serializers.Serializer):
    email_id = serializers.CharField(max_length=255)
    password = serializers.CharField(
        style={'input_type': 'password'},
        trim_whitespace=False,
        max_length=125,
        write_only=True
    )
    def validate(self, data):
        email_id = data.get('email_id')
        password = data.get('password')
        try:
            user = User.objects.get(email_id=email_id)
        except ObjectDoesNotExist:
            raise serializers.ValidationError('Invalid email.')

        if not user.is_active:
            raise serializers.ValidationError('This account is inactive.')

        if user.check_password(password):
            user = authenticate(request=self.context.get('request'), email_id=email_id, password=password)
        else:
            raise serializers.ValidationError('Password is incorrect!.')
        
        data['user'] = user
        return data
    
