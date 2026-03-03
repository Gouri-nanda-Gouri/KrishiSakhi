from django.shortcuts import render 
from Guest.models import *
from Admin.models import *
from Nursery.models import*
from Farmer.models import*

def HomePage(request):
  if 'nid' not in request.session:
        return redirect('Guest:Login')
  return render(request,'Nursery/Homepage.html')

def MyProfile(request):
  if 'nid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_nursery.objects.get(id=request.session['nid'])
  return render(request,'Nursery/MyProfile.html',{'nurseryData':user})

def EditProfile(request):
  if 'nid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_nursery.objects.get(id=request.session['nid'])
  if request.method=="POST":
    name=request.POST.get('txt_name')
    email=request.POST.get('txt_email')
    contact=request.POST.get('txt_contact')
    address=request.POST.get('txt_address')
    user.nursery_name=name
    user.nursery_email=email
    user.nursery_contact=contact
    user.nursery_address=address
    user.save()
    return render(request,'Nursery/EditProfile.html',{'msg':"Updated"})
  else:
    return render(request,'Nursery/EditProfile.html',{'nurseryData':user})

def ChangePassword(request):
  if 'nid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_nursery.objects.get(id=request.session['nid'])
  userdbpassword= user.nursery_password
  if request.method=="POST":
    oldpassword=request.POST.get('txt_oldpassword')
    newpassword=request.POST.get('txt_newpassword')
    print(newpassword)
    retypepassword=request.POST.get('txt_retype_password')
    print(retypepassword)

    if userdbpassword == oldpassword :
      if newpassword == retypepassword :
        user.nursery_password=newpassword
        user.save()
        return render(request,'Nursery/ChangePassword.html',{'msg':"Password Changed"}) 
      else:
        return render(request,'Nursery/ChangePassword.html',{'msg1':"Re-Type the password correctly"})
    else:
       return render(request,'Nursery/ChangePassword.html',{'msg1':"Incorrect Password!"})
    
  return render(request,'Nursery/ChangePassword.html')


def ViewProducts(request):
  if 'nid' not in request.session:
        return redirect('Guest:Login')
  productData=tbl_product.objects.all()
  return render(request,'Nursery/ViewProducts.html',{'productData':productData})

def AddStock(request,pid):
  if 'nid' not in request.session:
        return redirect('Guest:Login')
  product=tbl_product.objects.get(id=pid)
  stockData=tbl_stock.objects.all()
  user=tbl_nursery.objects.get(id=request.session['nid'])

  if request.method=='POST':
        stockquantity=request.POST.get('txt_quantity')
        
        tbl_stock.objects.create(stock_quantity=stockquantity,product=product,nursery=user)
        return render(request,'Nursery/AddStock.html',{'msg':"Inserted",'pid':pid})  
  else:
        return render(request,'Nursery/AddStock.html',{'stockData':stockData,'product':product,'pid':pid})

def delStock(request,did):
    if 'nid' not in request.session:
        return redirect('Guest:Login')
    tbl_stock.objects.get(id=did).delete()
    return render(request,'Nursery/AddStock.html',{'msg':"Deleted"})

def editStock(request,pid,did):
    if 'nid' not in request.session:
        return redirect('Guest:Login')
    product=tbl_product.objects.get(id=pid)
    editData=tbl_stock.objects.get(id=did)
    if request.method =='POST':
        stockquantity=request.POST.get('txt_quantity')
        editData.stock_quantity=stockquantity
        editData.save()
        return render(request,'Nursery/AddStock.html',{'msg':"Updated",'pid':pid,'did':did})
    else:
        return render(request,'Nursery/AddStock.html',{'editData':editData,'product':product})

def ViewRequest(request):
  if 'nid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_nursery.objects.get(id=request.session['nid'])
  requestData=tbl_productrequest.objects.filter(nursery=user)
  return render(request,'Nursery/ViewRequest.html',{'requestData':requestData})

def ApproveRequest(request, rid):
    if 'nid' not in request.session:
        return redirect('Guest:Login')
    req = tbl_productrequest.objects.get(id=rid)

    stock = tbl_stock.objects.filter(
        product=req.product,
        nursery=req.nursery
    ).first()

    nursery = tbl_nursery.objects.get(id=request.session['nid'])
    requestData = tbl_productrequest.objects.filter(nursery=nursery)

    if stock:
        if int(stock.stock_quantity) >= req.productrequest_quantity:
            req.productrequest_status = 1   # Approved
            req.save()
            msg = "Request Approved Successfully"
        else:
            msg = "Stock not available!"
    else:
        msg = "Stock not found!"

    return render(request, 'Nursery/ViewRequest.html', {
        'requestData': requestData,
        'msg': msg
    })


def RejectRequest(request, rid):
    if 'nid' not in request.session:
        return redirect('Guest:Login')
    req = tbl_productrequest.objects.get(id=rid)
    req.productrequest_status = 2
    req.save()
    return redirect('Nursery:ViewRequest')

def Logout(request):
    del request.session["nid"]
    return redirect("Guest:Login")
    

   

  









