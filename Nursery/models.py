from django.db import models
from Guest.models import *
from Admin.models import *

class tbl_stock(models.Model):
    stock_quantity=models.CharField(max_length=50)
    stock_date=models.DateField(auto_now_add=True)
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE)
    nursery=models.ForeignKey(tbl_nursery,on_delete=models.CASCADE)


 
