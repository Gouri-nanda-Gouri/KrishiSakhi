from django.shortcuts import render
from Guest.models import *
from User.models import *

# Create your views here.
def HomePage(request):
  return render(request,'User/Homepage.html')

def MyProfile(request):
  user=tbl_user.objects.get(id=request.session['uid'])
  return render(request,'User/MyProfile.html',{'userdata':user})

def EditProfile(request):
  user=tbl_user.objects.get(id=request.session['uid'])
  if request.method=="POST":
    name=request.POST.get('txt_name')
    email=request.POST.get('txt_email')
    contact=request.POST.get('txt_contact')
    address=request.POST.get('txt_address')
    user.user_name=name
    user.user_email=email
    user.user_contact=contact
    user.user_address=address
    user.save()
    return render(request,'User/EditProfile.html',{'msg':"Updated"})
  else:
    return render(request,'User/EditProfile.html',{'userdata':user})


def ChangePassword(request):
  user=tbl_user.objects.get(id=request.session['uid'])
  userdbpassword= user.user_password
  if request.method=="POST":
    oldpassword=request.POST.get('txt_oldpassword')
    newpassword=request.POST.get('txt_newpassword')
    print(newpassword)
    retypepassword=request.POST.get('txt_retype_password')
    print(retypepassword)

    if userdbpassword == oldpassword :
      if newpassword == retypepassword :
        user.user_password=newpassword
        user.save()
        return render(request,'User/ChangePassword.html',{'msg':"Password Changed"}) 
      else:
        return render(request,'User/ChangePassword.html',{'msg1':"Re-Type the password correctly"})
    else:
       return render(request,'User/ChangePassword.html',{'msg1':"Incorrect Password!"})
    
  return render(request,'User/ChangePassword.html')


def Complaint(request):
  user=tbl_user.objects.get(id=request.session['uid'])
  complaintData=tbl_complaint.objects.all()
  if request.method=='POST':
    title=request.POST.get('txt_title')
    content=request.POST.get('txt_content')
    date=request.POST.get('')
    reply=request.POST.get('')
    tbl_complaint.objects.create(complaint_title=title,complaint_content=content,user_id=user)
    return render(request,'User/Complaint.html',{'msg':"Inserted"})
  else:
        return render(request,'User/Complaint.html',{'complaintData':complaintData})

def delComplaint(request,did):
    tbl_complaint.objects.get(id=did).delete()
    return render(request,'User/Complaint.html',{'msg':"deleted"})


