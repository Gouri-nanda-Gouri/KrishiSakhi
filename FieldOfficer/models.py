from django.db import models
from Admin.models import *
from Farmer.models import *


class tbl_report(models.Model):
    report_file=models.FileField(upload_to='Assets/User/Photo/')
    report_details=models.CharField(max_length=500)
    request=models.ForeignKey(tbl_request,on_delete=models.CASCADE,null=True)
    report_date=models.DateField(auto_now_add=True)
