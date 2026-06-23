from .models import *

# User type Tables
def UserTypeCreations():
    UserType.objects.bulk_create(
        [
            UserType(usertypeid=1, usertype="Super Admin"),
            UserType(usertypeid=2, usertype="Admin"),
            UserType(usertypeid=3, usertype="Customer"),
        ]
    )

# Status Table
def StatusCreation():
    Status.objects.bulk_create(
        [
            Status(
                statusid=1,
                status_name="Approved",
                status_message=None,
                status_color="success",
            ),
            Status(
                statusid=2,
                status_name="Rejected",
                status_message=None,
                status_color="danger",
            ),
            Status(
                statusid=3,
                status_name="Completed",
                status_message=None,
                status_color="success",
            ),
            Status(
                statusid=4,
                status_name="Pending",
                status_message=None,
                status_color="warning",
            ),
            Status(
                statusid=5,
                status_name="Free",
                status_message=None,
                status_color="success",
            ),
            Status(
                statusid=6,
                status_name="Paid",
                status_message=None,
                status_color="success",
            ),
            Status(
                statusid=7,
                status_name="Declined",
                status_message=None,
                status_color="danger",
            ),
            Status(
                statusid=8,
                status_name="Success",
                status_message=None,
                status_color="success",
            ),
            Status(
                statusid=9,
                status_name="Failed",
                status_message=None,
                status_color="success",
            ),
            Status(
                statusid=10,
                status_name="Responded",
                status_message=None,
                status_color="success",
            ),
            
        ]
    )