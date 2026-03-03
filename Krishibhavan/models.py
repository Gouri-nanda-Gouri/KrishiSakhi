from django.db import models
from Admin.models import *
from Krishibhavan.models import *


class tbl_fieldofficer(models.Model):
    fieldofficer_name=models.CharField(max_length=50)
    fieldofficer_email=models.CharField(max_length=50)
    fieldofficer_password=models.CharField(max_length=50)
    fieldofficer_contact=models.CharField(max_length=50)
    fieldofficer_address=models.CharField(max_length=50)
    fieldofficer_photo=models.FileField(upload_to='Assets/User/Photo/')
    fieldofficer_proof=models.FileField(upload_to='Assets/User/Photo/')
    fieldofficer_doj=models.CharField(max_length=50)
    krishibhavan=models.ForeignKey(tbl_krishibhavan,on_delete=models.CASCADE)
