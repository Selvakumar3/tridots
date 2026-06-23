from django.urls import path,re_path
from webapp import views

urlpatterns=[
    
    path("", views.login_screen, name="user-login"),
    path("user-register/", views.register_screen, name="user-register"),
    path("user-logout/", views.user_logout, name="user-logout"),
    path("dashboard/", views.dashboard_screen, name="dashboard"),
    
]