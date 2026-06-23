import traceback
from apiapp.models import *
from datetime import datetime
from apiapp.serializers import *
from apiapp.bulk_creation import *
from django.db import transaction
from rest_framework import status
from django.db import transaction
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import RestrictedError
from django.contrib.auth import authenticate
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.authentication import JWTAuthentication
from apiapp.utils import *
from django.utils.crypto import get_random_string
import json
import ast
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.db.models import F
from .utils import GetResponseData, ApiErrorResponse

# Call function for bulk creations ::
def callbulkCreation():
    if Status.objects.all().exists() == False:
        StatusCreation()
   
# Register
class RegisterAPI(APIView):
    def post(self, request):
        try:
            mobile_number = request.data.get('mobile_number')
            email_id = request.data.get('email_id')
          
            if User.objects.filter(mobile_number=mobile_number).exists():
                return Response({'message':"This Mobile number is already exists","status":status.HTTP_400_BAD_REQUEST},status.HTTP_400_BAD_REQUEST)
            if User.objects.filter(email_id=email_id).exists():
                return Response({'message':"This Email is already exists","status":status.HTTP_400_BAD_REQUEST},status.HTTP_400_BAD_REQUEST)
                
            serializer_class = Registerserializer(data=request.data)
            if serializer_class.is_valid():
                
                with transaction.atomic():
                    serializer_class.save()
                return Response({'message':serializer_class.data,"status":status.HTTP_201_CREATED},status.HTTP_201_CREATED)
            else:
                return Response({'message':serializer_class,"status":status.HTTP_400_BAD_REQUEST},status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'message':e,"status":status.HTTP_400_BAD_REQUEST},status.HTTP_400_BAD_REQUEST)
        
# Login ::
class LoginAPI(APIView):
    def post(self, request, *args, **kwargs):
        try:
            
            existing_user = User.objects.filter(email_id=request.data.get('email_id'))
            user_active = User.objects.filter(email_id=request.data.get('email_id'),is_active=True)
          
            if existing_user.exists():
                if user_active.exists():
                    serializer_class = LoginSerializer(data=request.data, context={'request': request})
                    if serializer_class.is_valid():
                        callbulkCreation()
                        user = serializer_class.validated_data['user']
                        email_id = serializer_class.validated_data['email_id']
                        password = serializer_class.validated_data['password']
                        user_data =  User.objects.get(email_id=email_id)
                    
                        if user_data.email_id == email_id and user_data.check_password(password):
                            refresh = RefreshToken.for_user(user)
                            user_active.update(last_login=datetime.now())
                   
                            if user_data.profile_image and user_data.profile_image.name:
                                profile_image = request.build_absolute_uri(user_data.profile_image.url)
                            else:
                                profile_image = '' 
                        
                            data = {
                                'user_id': user_data.id,
                                "status": status.HTTP_202_ACCEPTED,
                                'refresh_token': str(refresh),
                                'token': str(refresh.access_token),
                                'username': user_data.username,
                                'is_super_admin': user_data.is_super_admin,
                                'is_admin': user_data.is_admin,
                                'profile_image': profile_image,
                                'email_id': user_data.email_id,
                                'display_name': user_data.username,
                                'gender': user_data.gender,
                                'mobile_number': user_data.mobile_number,
                                "message": " User logged in Successfully"
                            }
                            return Response(data=data, status=status.HTTP_202_ACCEPTED)
                        else:
                            return Response({'message': 'Password is incorrect'}, status=status.HTTP_400_BAD_REQUEST)
                        
                    else:
                        return Response({'message':serializer_class,"status":status.HTTP_400_BAD_REQUEST},status.HTTP_400_BAD_REQUEST) 
                else:
                    return Response({'message': 'This account is inactive.'}, status=status.HTTP_401_UNAUTHORIZED)
            else:
                return Response({'message': 'Enter valid email.'}, status=status.HTTP_401_UNAUTHORIZED)
        except Exception as e:
            return Response({'message':e,"status":status.HTTP_400_BAD_REQUEST},status.HTTP_400_BAD_REQUEST)
        
# LOGOUT function 
class LogoutAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self,request):
        try:
            refresh_token = request.data.get("refresh_token")
            user_id = request.data.get("user_id")
        
            with transaction.atomic():
                if refresh_token:
                    token = RefreshToken(refresh_token)
                    token.blacklist()
            return Response(
                data={"message": "Logout successful"}, status=status.HTTP_205_RESET_CONTENT
            )
     
        except Exception as e:
           return Response({'message':e,"status":status.HTTP_400_BAD_REQUEST},status.HTTP_400_BAD_REQUEST)
        


