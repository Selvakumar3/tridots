import os
from django.db import models
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager,PermissionsMixin
from django.db.models.signals import post_save
from django.dispatch import receiver
from decimal import Decimal
from django.conf import settings
from django.core.exceptions import ValidationError

# User Table ::
class Usermanager(BaseUserManager):
    def create_user(self, mobile_number, password=None, **kwargs):
        user = self.model(mobile_number=mobile_number, **kwargs)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, mobile_number, email_id=None, password=None, **kwargs):
        user = self.create_user(
            mobile_number=mobile_number,
            email_id=email_id,
            password=password,
            is_super_admin=True,
            is_admin=True,
            **kwargs,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    
class User(AbstractBaseUser, PermissionsMixin):
    GENDER_CHOICES = [
        ("M", "Male"),
        ("F", "Female"),
        ("O", "Other"),
    ]
    username = models.CharField(
        max_length=100,
        unique=True,
        null=True,
        blank=True,
        error_messages={"unique": "This username already exists."},
    )
    usertype = models.ForeignKey(
        "UserType",
        on_delete=models.RESTRICT,
        null=True,
        blank=True,
        related_name="user_type_id",
    )
    display_name = models.CharField(max_length=100, null=True, blank=True)
    doj = models.DateField(null=True, blank=True)
    email_id = models.EmailField(unique=True, null=True)
    mobile_number = models.CharField(unique=True, max_length=30, null=True, blank=True)
    profile_image = models.ImageField(
        upload_to="user/userprofile/", null=True, blank=True
    )
    gender = models.CharField(
        max_length=30, choices=GENDER_CHOICES, null=True, blank=True
    )
    is_super_admin = models.BooleanField(default=False, null=True, blank=True)
    is_admin = models.BooleanField(default=False, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(
        "User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="usercreated_by",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        "User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="useredited_by",
    )
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    last_login = models.DateTimeField(null=True, blank=True)

    objects = Usermanager()
    USERNAME_FIELD = "email_id"
    REQUIRED_FIELDS = ["password","mobile_number"]

    def has_perm(self, perm, obj=None):
        return self.is_super_admin

    def has_module_perms(self, app_label):
        return self.is_super_admin

    def __str__(self):
        return self.username

    
class UserType(models.Model):
    usertypeid = models.BigAutoField(primary_key=True, editable=False)
    usertype = models.CharField(max_length=500)
    
class Status(models.Model):
    statusid = models.IntegerField(primary_key=True, editable=False)
    status_name = models.CharField(max_length=100)
    status_color = models.CharField(max_length=100, blank=True, null=True)
    status_message = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.status_name


