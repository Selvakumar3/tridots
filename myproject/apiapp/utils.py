from rest_framework.response import Response
from rest_framework import status
from apiapp.models import *
import traceback
from django.db.models import Max
from django.conf import settings
from datetime import datetime
from datetime import datetime, timedelta, timezone
from django.utils.timezone import localtime

# API Response ::
class ApiErrorResponse:
    @staticmethod
    def serializer_error(className, request, serializer, user_id=None):
        errors = serializer.errors
      
        if serializer.errors.get("non_field_errors", ""):
            errors = serializer.errors["non_field_errors"][0]
        elif serializer.errors.get("email", ""):
            errors = serializer.errors["email"][0]

        Ip = request.META["REMOTE_ADDR"]
        msg = {"status": status.HTTP_400_BAD_REQUEST, "message": errors}

        return Response(msg, status=status.HTTP_400_BAD_REQUEST)

    @staticmethod
    def exception_error(className, request, e, user_id=None):
        log_msg = {"error": str(e), "traceback": traceback.format_exc()}
        Ip = request.META["REMOTE_ADDR"]
        mode = None
        error = {
            "status": status.HTTP_400_BAD_REQUEST,
            "message": str(e),
        }
        return Response(error, status=status.HTTP_400_BAD_REQUEST)

    @staticmethod
    def restricted_error(className, request, errorName, user_id=None):
        Ip = request.META["REMOTE_ADDR"]
        error_message = f"{errorName} is being referenced with another instance"
        error_data = {"status": status.HTTP_409_CONFLICT, "message": error_message}

    @staticmethod
    def validation_error(msg, user_status):
        error_data = {"status": user_status, "message": msg}
        return Response(error_data, status=user_status)

# ============================= Queryset  ORM =======================================================::

def getFirstObject(model):
    return model.objects.first()

def getLastObject(model):
    return model.objects.last()

def getAllObject(model):
    return model.objects.all()

def getObject(model, filter_params={}):
    return model.objects.get(**filter_params)

def getAllObjectWithFilter(model, filter_params={}):
    return model.objects.filter(**filter_params)

def getAllObjectWithPrefetchFilter(model, prefetch_value, filter_params={}):
    return model.objects.prefetch_related(prefetch_value).filter(**filter_params)

def getObjectWithExcludeFilter(model, filter_params={}):
    return model.objects.exclude(**filter_params)

def GetResponseData(status, message):
    response_data = {"status": status, "message": message}
    return response_data

class StatusTypeData:
    APPROVED = 1
    REJECTED = 2
    COMPLETED = 3
    PENDING = 4
    FREE = 5
    PAID = 6
    DECLINED = 7
    SUCCESS = 8
    FAILED = 9
    RESPONDED = 10
