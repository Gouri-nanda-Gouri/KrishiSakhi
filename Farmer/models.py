from django.db import models
from Farmer.models import *
from Admin.models import *
from Krishibhavan.models import *
from Guest.models import *

class tbl_apply(models.Model):
    application_date = models.DateField(auto_now_add=True)
    farmer = models.ForeignKey(tbl_farmer, on_delete=models.CASCADE)
    certificate = models.ForeignKey(tbl_certificate, on_delete=models.CASCADE, null=True, )
    subsidy = models.ForeignKey(tbl_subsidies,on_delete=models.CASCADE,null=True)
    krishibhavan = models.ForeignKey(tbl_krishibhavan,on_delete=models.CASCADE,null=True)
    fieldofficer = models.ForeignKey(tbl_fieldofficer,on_delete=models.CASCADE,null=True)
    field_visit_date = models.DateField(null=True)
    application_status = models.IntegerField(default=0)
    application_amount = models.IntegerField(default=0)
    application_remarks=models.CharField(max_length=50,null=True)
    application_description=models.CharField(max_length=50,null=True)

    

class tbl_applydoc(models.Model):
    apply = models.ForeignKey(tbl_apply, on_delete=models.CASCADE)
    certificatedoc = models.ForeignKey(tbl_certificatedoc, on_delete=models.CASCADE)
    applydoc_file = models.FileField(upload_to="Assets/ApplicationDocs/")

class tbl_productrequest(models.Model):
    productrequest_quantity=models.IntegerField(null=True)
    productrequest_date=models.DateField(auto_now_add=True)
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE, null=True, )
    productrequest_status= models.IntegerField(default=0)
    nursery=models.ForeignKey(tbl_nursery,on_delete=models.CASCADE, null=True, )
    productrequest_amount=models.DecimalField(max_digits=8,decimal_places=2,null=True)
    farmer=models.ForeignKey(tbl_farmer,on_delete=models.CASCADE, null=True, )

class tbl_request(models.Model):
    request_details=models.CharField(max_length=500,null=True)
    request_address=models.CharField(max_length=500,null=True)
    requesttype=models.ForeignKey(tbl_requesttype,on_delete=models.CASCADE, null=True, )
    fieldofficer=models.ForeignKey(tbl_fieldofficer,on_delete=models.CASCADE, null=True, )
    krishibhavan=models.ForeignKey(tbl_krishibhavan,on_delete=models.CASCADE, null=True, )
    farmer=models.ForeignKey(tbl_farmer,on_delete=models.CASCADE, null=True, )
    request_status=models.IntegerField(default=0)
    request_date=models.DateField(auto_now_add=True)

class tbl_feedback(models.Model):
    feedback_content=models.CharField(max_length=500,null=True)
    farmer=models.ForeignKey(tbl_farmer,on_delete=models.CASCADE, null=True, )
    feedback_date= models.DateField(auto_now_add=True)

class tbl_post(models.Model):
    farmer=models.ForeignKey(tbl_farmer, on_delete=models.CASCADE, null=True)
    krishibhavan=models.ForeignKey(tbl_krishibhavan, on_delete=models.CASCADE, null=True)
    post_title=models.CharField(max_length=100,null=True)
    post_description=models.CharField(max_length=500,null=True)
    post_photo=models.FileField(upload_to="Assets/ApplicationDocs/")
    post_date=models.DateField(auto_now_add=True)
   
    


