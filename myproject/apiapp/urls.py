from django.urls import path,re_path
from apiapp import views

urlpatterns=[

    # User Login and Logout
    path('register/',views.RegisterAPI.as_view(), name='register'),
    path('login/',views.LoginAPI.as_view(),name='login'),
    path('v1/auth/logout/', views.LogoutAPI.as_view(), name='user_logout'),

]