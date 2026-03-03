from django.db import models
from Admin.models import *

# Create your models here.
class tbl_district(models.Model):
    district_name=models.CharField(max_length=50)


class tbl_category(models.Model):
    category_name=models.CharField(max_length=50)

class tbl_admin(models.Model):
    admin_name=models.CharField(max_length=50)
    admin_email=models.CharField(max_length=50)
    admin_password=models.CharField(max_length=50)

class tbl_place(models.Model):
    district=models.ForeignKey(tbl_district,on_delete=models.CASCADE)
    place_name=models.CharField(max_length=50)


class tbl_subcategory(models.Model):
    category=models.ForeignKey(tbl_category,on_delete=models.CASCADE)
    subcategory_name=models.CharField(max_length=50)


class tbl_krishibhavan(models.Model):
    krishibhavan_name=models.CharField(max_length=50)
    krishibhavan_email=models.CharField(max_length=50)
    krishibhavan_password=models.CharField(max_length=50)
    krishibhavan_contact=models.CharField(max_length=50)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    krishibhavan_address=models.CharField(max_length=50)
    krishibhavan_photo=models.FileField(upload_to='Assets/User/Photo/')

class tbl_krishibhavanofficer(models.Model):
    krishibhavanofficer_name=models.CharField(max_length=50)
    krishibhavanofficer_email=models.CharField(max_length=50)
    krishibhavanofficer_contact=models.CharField(max_length=50)
    krishibhavanofficer_address=models.CharField(max_length=50)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    krishibhavan=models.ForeignKey(tbl_krishibhavan,on_delete=models.CASCADE)
    krishibhavanofficer_photo=models.FileField(upload_to='Assets/User/Photo/')
    krishibhavanofficer_proof=models.FileField(upload_to='Assets/User/Photo/')
    krishibhavanofficer_doj=models.CharField(max_length=50)

class tbl_producttype(models.Model):
    producttype_name=models.CharField(max_length=50)

class tbl_product(models.Model):
    product_name=models.CharField(max_length=50)
    product_details=models.CharField(max_length=50)
    product_photo=models.FileField(upload_to='Assets/User/Photo/')
    product_type=models.ForeignKey(tbl_producttype,on_delete=models.CASCADE)
    product_price=models.DecimalField(max_digits=8,decimal_places=2,null=True)
    product_status=models.IntegerField(default=0)

class tbl_crop(models.Model):
    crop_name=models.CharField(max_length=50)
    crop_details=models.CharField(max_length=50)
    crop_photo=models.FileField(upload_to='Assets/User/Photo/')

class tbl_farmertype(models.Model):
    farmertype_name=models.CharField(max_length=50)

class tbl_certificate(models.Model):
    certificate_name=models.CharField(max_length=50)
    certificate_description=models.CharField(max_length=50)
    certificate_file=models.FileField(upload_to='Assets/User/Photo/')
    
    certificate_validity=models.IntegerField(max_length=50)
    certificate_renewable=models.CharField(max_length=50)
    certificate_status=models.IntegerField(default=0)
    certificate_createddate=models.DateField(auto_now_add=True)

class tbl_subsidies(models.Model):
    subsidy_name=models.CharField(max_length=50)
    subsidy_description=models.CharField(max_length=50)
    subsidy_file=models.FileField(upload_to='Assets/User/Photo/')
    subsidy_startdate=models.DateField()
    subsidy_enddate=models.DateField()
    subsidy_status=models.IntegerField(default=0)
    subsidy_createddate=models.DateField(auto_now_add=True)
    subsidy_amount=models.IntegerField(default=0)

class tbl_doctype(models.Model):
     doctype_name=models.CharField(max_length=50)

    
class tbl_certificatedoc(models.Model):
   doctype=models.ForeignKey(tbl_doctype,on_delete=models.CASCADE)
   certificate=models.ForeignKey(tbl_certificate,on_delete=models.CASCADE,null=True)
   subsidies=models.ForeignKey(tbl_subsidies,on_delete=models.CASCADE,null=True)

class tbl_documentary(models.Model):
    documentary_file=models.FileField(upload_to='Assets/User/Photo/')
    crop=models.ForeignKey(tbl_crop,on_delete=models.CASCADE)


class tbl_soiltest(models.Model):
    soiltest_title=models.CharField(max_length=50)
    soiltest_description=models.CharField(max_length=50)

class tbl_requesttype(models.Model):
     requesttype_name=models.CharField(max_length=50)

    

   
    

    
    

