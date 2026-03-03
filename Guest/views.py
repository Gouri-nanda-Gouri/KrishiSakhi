from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from Krishibhavan.models import *

def UserRegistration(request):
    districtData=tbl_district.objects.all()
    placeData=tbl_place.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        gender=request.POST.get('gender')
        dob=request.POST.get('txt_date')
        place=tbl_place.objects.get(id=request.POST.get('sel_place'))
        photo=request.FILES.get('file_photo')
        password=request.POST.get('txt_password')
        
        tbl_user.objects.create(user_name=name,user_email=email,user_contact=contact,user_address=address,user_gender=gender,user_dob=dob,user_place=place,user_photo=photo,user_password=password)
        tbl_admin.objects.create(admin_name=name,admin_email=email,admin_password=password)
        
        return render(request,'Guest/UserRegistration.html')
    else:
        return render(request,'Guest/UserRegistration.html',{'districtData':districtData,"placeData":placeData})

    

# Create your views here.



def AjaxPlace(request):
    districtid = request.GET.get('did')
    placedata = tbl_place.objects.filter(district=districtid)
    return render(request,'Guest/AjaxPlace.html',{'placedata':placedata})

def Login(request):
    email=request.POST.get('txt_email')
    password=request.POST.get('txt_password')

    admincount=tbl_admin.objects.filter(admin_email=email,admin_password=password).count()
    usercount=tbl_user.objects.filter(user_email=email,user_password=password).count()
    krishibhavancount=tbl_krishibhavan.objects.filter(krishibhavan_email=email,krishibhavan_password=password).count()
    fieldofficercount=tbl_fieldofficer.objects.filter(fieldofficer_email=email,fieldofficer_password=password).count()
    nurserycount=tbl_nursery.objects.filter(nursery_email=email,nursery_password=password).count()
    farmercount=tbl_farmer.objects.filter(farmer_email=email,farmer_password=password).count()
    

    if admincount>0:
        admindata=tbl_admin.objects.get(admin_email=email,admin_password=password)
        request.session['aid']=admindata.id
        return redirect('Admin:HomePage')

    elif usercount>0:
        userdata=tbl_user.objects.get(user_email=email,user_password=password)
        request.session['uid']=userdata.id
        return redirect('User:HomePage')

    elif krishibhavancount>0:
        krishibhavandata=tbl_krishibhavan.objects.get(krishibhavan_email=email,krishibhavan_password=password)
        request.session['kid']=krishibhavandata.id
        return redirect('Krishibhavan:HomePage')
    
    elif fieldofficercount>0:
        FieldOfficerData=tbl_fieldofficer.objects.get(fieldofficer_email=email,fieldofficer_password=password)
        request.session['fid']=FieldOfficerData.id
        return redirect('FieldOfficer:HomePage')
    

    elif nurserycount>0:
        nurseryData=tbl_nursery.objects.get(nursery_email=email,nursery_password=password)
        request.session['nid']=nurseryData.id
        if nurseryData.nursery_status == 0:
             return render(request,'Guest/Login.html',{'msg':"Verification pending"})
        elif nurseryData.nursery_status == 1:

            return redirect('Nursery:HomePage')
        elif nurseryData.nursery_status == 2: 
             return render(request,'Guest/Login.html',{'msg':"Verification Rejected"})


    elif farmercount>0:
        farmerData=tbl_farmer.objects.get(farmer_email=email,farmer_password=password)
        request.session['bid']=farmerData.id
        if farmerData.farmer_status == 0:
             return render(request,'Guest/Login.html',{'msg':"Verification pending"})
        elif farmerData.farmer_status == 1:

            return redirect('Farmer:HomePage')
        elif farmerData.farmer_status == 2: 
             return render(request,'Guest/Login.html',{'msg':"Verification Rejected"})

    

    return render(request,'Guest/Login.html')

        
def NurseryRegistration(request):
    
    districtData=tbl_district.objects.all()
    placeData=tbl_place.objects.all()
    NurseryData=tbl_nursery.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        password=request.POST.get('txt_password')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        photo=request.FILES.get('txt_photo')
        proof=request.FILES.get('txt_proof')
        doj=request.POST.get('txt_doj')

        krishibhavan=tbl_krishibhavan.objects.get(id=request.POST.get('sel_krishibhavan'))
        
        tbl_nursery.objects.create(nursery_name=name,nursery_email=email,nursery_password=password,nursery_contact=contact,nursery_address=address,nursery_photo=photo,nursery_proof=proof,nursery_doj=doj,krishibhavan=krishibhavan)
        return render(request,'Guest/NurseryRegistration.html',{'msg':"Registered"})
    else:
        return render(request,'Guest/NurseryRegistration.html',{"districtData":districtData,'NurseryData':NurseryData})

def FarmerRegistration(request):
    districtData=tbl_district.objects.all()
    placeData=tbl_place.objects.all()
    krishibhavanData=tbl_krishibhavan.objects.all()
    farmerData=tbl_farmer.objects.all()
    farmertypeData=tbl_farmertype.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        password=request.POST.get('txt_password')
        gender=request.POST.get('txt_gender')
        dob=request.POST.get('txt_dob')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        krishibhavan=tbl_krishibhavan.objects.get(id=request.POST.get('sel_krishibhavan'))
        photo=request.FILES.get('txt_photo')
        aadharcard=request.FILES.get('txt_aadharcard')
        rationcard=request.FILES.get('txt_rationcard')
        farmertype=tbl_farmertype.objects.get(id=request.POST.get('sel_farmertype'))
        document1=request.FILES.get('txt_doc1')
        document2=request.FILES.get('txt_doc2')
        document3=request.FILES.get('txt_doc3')
        bankpassbook=request.FILES.get('txt_passbook')
        tbl_farmer.objects.create(farmer_name=name,farmer_email=email,farmer_password=password,farmer_gender=gender,farmer_dob=dob,farmer_contact=contact,farmer_address=address,krishibhavan=krishibhavan,farmer_photo=photo,farmer_aadharcard=aadharcard,farmer_rationcard=rationcard, farmertype=farmertype,farmer_document1=document1,farmer_document2=document2,farmer_document3=document3,farmer_bankpassbook=bankpassbook)
        return render(request,'Guest/FarmerRegistration.html',{'msg':"Registered"})
    else:
        return render(request,'Guest/FarmerRegistration.html',{'farmerData':farmerData,'farmertypeData':farmertypeData,'krishibhavanData':krishibhavanData,'districtData':districtData})


def index(request):
    return render(request,'Guest/index.html')



    


        



    






    


