import json
import requests
import traceback
from django.http import JsonResponse
from django.contrib import messages
from django.conf import settings
from rest_framework import status
from django.db import transaction
from django.urls import reverse
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from apiapp.models import *
url = settings.API_URL
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

class CommonMessages:
    @staticmethod

    def create(msg):
        return  f"{msg} created successfully"
    
    def update(msg):
        return f"{msg} updated successfully"
    
    def failed(msg):
        return f"Failed to update {msg}"
    
    def create_failed(msg):
        return f"Failed to create {msg}"
    
    def delete (msg):
        return f"{msg} deleted successfully"
    
    def delete_failed (msg):
        return f"Failed to delete {msg}"
    
    def restrict_delete (msg):
        return f"{msg} is being referenced with another instance"
    
    def update_status (msg):
        return f"{msg} status updated successfully"
    
    def account_register(msg):
        return f"your mobile no - {msg} is register successfully"

# registeration ::
def register_screen(request):
    try:
        if request.method == 'POST':
            password_1 = request.POST.get('password')
            password_2 = request.POST.get('confirmPassword')
            mobile = request.POST.get('txtMobileNo')
        
            if password_1 == password_2:
                data = {
                    'mobile_number': mobile,
                    'email_id': request.POST.get('txtEmail'),
                    'username': request.POST.get('txtUserName'),
                    'password':password_1,
                    'password2':password_2
                }
                register = requests.post(f'{url}/api/register/',data=data)
                if register.status_code == status.HTTP_201_CREATED:
                    messages.success(request, 'Account register successfully !')
                    return redirect('/')
                else:
                    error = register.json()
                    messages.error(request, error['message'])
                    return render(request, 'register.html', {'errors': error, 'data': data})
                
            else:
                messages.error(request, "Both Password must be same")
                return redirect('user-register')
        else:   
            return render(request,'register.html')
    except Exception as e:
        print('-----ERROR-------',e)

# Login :: 
def login_screen(request):
    try:
        if request.method == 'POST':
            data = {
                    'email_id': request.POST.get('txtEmail'),
                    'password': request.POST.get('txtPassword')
                }
            login_data = requests.post(f'{url}/api/login/',data=data)            
            if login_data.status_code == status.HTTP_202_ACCEPTED:
                user_data = login_data.json()
                request.session['user_id']=user_data.get('user_id')
                request.session['token']=user_data.get('token')
                request.session['refresh_token']=user_data.get('refresh_token')
                request.session['is_super_admin']=user_data.get('is_super_admin')
                request.session['is_admin']=user_data.get('is_admin')
                request.session['username']= user_data.get('username')
                request.session['display_name']= user_data.get('display_name')
                request.session['email_id'] = user_data.get('email_id')
                request.session['gender'] = user_data.get('gender')
                request.session['mobile_number'] = user_data.get('mobile_number')
                request.session['profile_image'] = user_data.get('profile_image')
                messages.success(request, 'Logged in Successfully')
                return redirect('dashboard')
            else:
                error = login_data.json()
                error_message = error.get('message')
                if 'non_field_errors' in error_message:
                    msg = error_message['non_field_errors'][0]   
                else:
                    msg =  error_message          
                context = {'data':data}
                messages.error(request,msg)
                return render(request, 'login.html', context=context)
        else:
            return render(request,'login.html')
        
    except Exception as e:
        print('-----ERROR--aa-----',e)
    
# Logout ::
def user_logout(request):
    try:
        user_id = request.session.get("user_id")
        token = request.session.get("token")
        refresh_token = request.session.get("refresh_token")

        headers = {"Authorization": f"Bearer {token}"}
        data = {
            "user_id": user_id,
            "refresh_token": refresh_token,
            "logout_type":"WEB"
        }
        logout_response = requests.post(
            f"{url}/api/v1/auth/logout/",
            data=data,
            headers=headers,
        )
  
        if logout_response.status_code == status.HTTP_205_RESET_CONTENT:
            request.session.flush()
            messages.success(request, "Logged out successfully!")
            return redirect("/")
        else:
            messages.error(request, "Failed to log out!")
            return redirect("/")
    except Exception as e:
        print('-----ERROR-------',e)

def dashboard_screen(request):
    try:
        my_dict = {}
        my_dict['user_id'] = request.session.get("user_id")
        my_dict['username'] = request.session.get("username")
        my_dict['token'] = request.session.get("token")
        my_dict['email_id'] = request.session.get("email_id")
        return render(request, 'dashboard.html', context=my_dict)
    except Exception as e:
        print('-----ERROR-------',e)


    
