from django.db import models
from Admin.models import *
from Guest.models import *

# Create your models here.
class tbl_user(models.Model):
    user_name=models.CharField(max_length=50)
    user_email=models.CharField(max_length=50)
    user_contact=models.CharField(max_length=50)
    user_address=models.CharField(max_length=50)
    user_gender=models.CharField(max_length=50)
    user_dob=models.CharField(max_length=50)
    user_place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    user_photo=models.FileField(upload_to='Assets/User/Photo/')
    user_password=models.CharField(max_length=50)


class tbl_nursery(models.Model):
    nursery_name=models.CharField(max_length=50)
    nursery_email=models.CharField(max_length=50)
    nursery_password=models.CharField(max_length=50)
    nursery_contact=models.CharField(max_length=50)
    nursery_address=models.CharField(max_length=50)
    nursery_photo=models.FileField(upload_to='Assets/User/Photo/')
    nursery_proof=models.FileField(upload_to='Assets/User/Photo/')
    nursery_doj=models.CharField(max_length=50)
    nursery_status=models.IntegerField(default=0)
    krishibhavan=models.ForeignKey(tbl_krishibhavan,on_delete=models.CASCADE)

class tbl_farmer(models.Model):
    farmer_name=models.CharField(max_length=50)
    farmer_email=models.CharField(max_length=50)
    farmer_password=models.CharField(max_length=50)
    farmer_gender=models.CharField(max_length=50)
    farmer_dob=models.CharField(max_length=50)
    farmer_contact=models.CharField(max_length=50)
    farmer_address=models.CharField(max_length=50)
    krishibhavan=models.ForeignKey(tbl_krishibhavan,on_delete=models.CASCADE)
    farmer_photo=models.FileField(upload_to='Assets/User/Photo/')
    farmer_aadharcard=models.FileField(upload_to='Assets/User/Photo/')
    farmer_rationcard=models.FileField(upload_to='Assets/User/Photo/')
    farmertype=models.ForeignKey(tbl_farmertype,on_delete=models.CASCADE)
    farmer_document1=models.FileField(upload_to='Assets/User/Photo/',null=True)
    farmer_document2=models.FileField(upload_to='Assets/User/Photo/',null=True)
    farmer_document3=models.FileField(upload_to='Assets/User/Photo/',null=True)
    farmer_bankpassbook=models.FileField(upload_to='Assets/User/Photo/')
    farmer_status=models.IntegerField(default=0)






    

    











    

