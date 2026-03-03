from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from User.models import *
from Farmer.models import *

# Create your views here.

def HomePage(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    return render(request,'Admin/HomePage.html')

    
def District(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    districtData=tbl_district.objects.all()
    if request.method=='POST':
        district=request.POST.get('txt_district')
        tbl_district.objects.create(district_name=district)
        return render(request,'Admin/District.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/District.html',{'district':districtData})

def delDistrict(request,did):
    tbl_district.objects.get(id=did).delete()
    return render(request,'Admin/District.html',{'msg':"Deleted"})


def Category(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    categoryData=tbl_category.objects.all()
    if request.method=='POST':
        category=request.POST.get('txt_category')
        tbl_category.objects.create(category_name=category)
        return render(request,'Admin/Category.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/Category.html',{'category':categoryData})

def delCategory(request,did):
    tbl_category.objects.get(id=did).delete()
    return render(request,'Admin/Category.html',{'msg':"Deleted"})





def AdminRegistration(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    adminData=tbl_admin.objects.all()
    if request.method=='POST':
        
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        password=request.POST.get('txt_password')
        tbl_admin.objects.create(admin_name=name,admin_email=email,admin_password=password)
        return render(request,'Admin/AdminRegistration.html',{'msg':"inserted"})
    else:
        return render(request,'Admin/AdminRegistration.html',{'adminRegistration':adminData})

def delAdminRegistration(request,did):
    tbl_admin.objects.get(id=did).delete()
    return render(request,'Admin/AdminRegistration.html',{'msg':"deleted"})

def editDistrict(request,did):
    editData=tbl_district.objects.get(id=did)
    if request.method =='POST':
        district=request.POST.get('txt_district')
        editData.district_name=district
        editData.save()
        return render(request,'Admin/District.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/District.html',{'editData':editData})    

def editCategory(request,did):
    editData=tbl_category.objects.get(id=did)
    if request.method =='POST':
        category=request.POST.get('txt_category')
        editData.category_name=category
        editData.save()
        return render(request,'Admin/Category.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/Category.html',{'editData':editData})  

def editAdminRegistration(request,did):
    editData=tbl_admin.objects.get(id=did)
    if request.method =='POST' :
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        password=request.POST.get('txt_password')
        editData.admin_name=name
        editData.admin_email=email
        editData.admin_password=password
        editData.save()
        return render(request,'Admin/AdminRegistration.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/AdminRegistration.html',{'editData':editData}) 


        

def Place(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    districtData=tbl_district.objects.all()
    placeData=tbl_place.objects.all()
    if request.method=='POST':
        place=request.POST.get('txt_place')
        district=tbl_district.objects.get(id=request.POST.get('sel_district'))
        tbl_place.objects.create(place_name=place,district=district)
        return render(request,'Admin/Place.html')
    else:
        return render(request,'Admin/Place.html',{'districtData':districtData,"placeData":placeData})


def SubCategory(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    categoryData=tbl_category.objects.all()
    subcategoryData=tbl_subcategory.objects.all()
    if request.method == 'POST':
        subcategory=request.POST.get('txt_subcategory')
        category=tbl_category.objects.get(id=request.POST.get('sel_category'))
        tbl_subcategory.objects.create(subcategory_name=subcategory,category=category)
        return render(request,'Admin/SubCategory.html')
    else:
        return render(request,'Admin/SubCategory.html',{'categoryData':categoryData,"subcategoryData":subcategoryData})


def delPlace(request,did):
    tbl_place.objects.get(id=did).delete()
    return render(request,'Admin/Place.html',{'msg':"Deleted"})

def editPlace(request,did):
    editData=tbl_place.objects.get(id=did)
    if request.method =='POST' :
        place=request.POST.get('txt_place')
        district=request.POST.get('txt_email')
        
        editData.place_name=place
        editData.admin_email=email
        
        editData.save()
        return render(request,'Admin/AdminRegistration.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/AdminRegistration.html',{'editData':editData}) 

def ViewComplaint(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    complaintData=tbl_complaint.objects.all()
    userData=tbl_user.objects.all()
  
    return render(request,'Admin/ViewComplaint.html',{'complaintData':complaintData,'userData':userData})


def Reply(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    editData=tbl_complaint.objects.get(id=did)
    if request.method =='POST' :
        reply=request.POST.get('txt_reply')
        editData.complaint_reply=reply
        editData.complaint_status=1
        editData.save()
        return render(request,'Admin/Reply.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/Reply.html')

def UserList(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    userdata=tbl_user.objects.all()
    return render(request,'Admin/UserList.html',{'userdata':userdata}) 

def KrishibhavanOfficerRegistration(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    krishibhavanOfficerData=tbl_krishibhavanofficer.objects.all()
    districtData=tbl_district.objects.all()
    placeData=tbl_place.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        place=tbl_place.objects.get(id=request.POST.get('sel_place'))
        krishibhavan=tbl_krishibhavan.objects.get(id=request.POST.get('sel_krishibhavan'))
        photo=request.FILES.get('txt_photo')
        proof=request.FILES.get('txt_proof')
        doj=request.POST.get('txt_doj')
        
        tbl_krishibhavanofficer.objects.create(krishibhavanofficer_name=name,krishibhavanofficer_email=email,krishibhavanofficer_contact=contact,krishibhavanofficer_address=address,place=place,krishibhavan=krishibhavan,krishibhavanofficer_photo=photo,krishibhavanofficer_proof=proof,krishibhavanofficer_doj=doj)
        return render(request,'Admin/KrishibhavanOfficerRegistration.html',{'msg':"Registered"})
    else:
        return render(request,'Admin/KrishibhavanOfficerRegistration.html',{'districtData':districtData,"placeData":placeData,"kdata":krishibhavanOfficerData})

def KrishibhavanRegistration(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    krishibhavanData=tbl_krishibhavan.objects.all()
    districtData=tbl_district.objects.all()
    placeData=tbl_place.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        password=request.POST.get('txt_password')
        contact=request.POST.get('txt_contact')
        place=tbl_place.objects.get(id=request.POST.get('sel_place'))
        address=request.POST.get('txt_address')
        photo=request.FILES.get('txt_photo')
        tbl_krishibhavan.objects.create(krishibhavan_name=name,krishibhavan_email=email,krishibhavan_password=password,krishibhavan_contact=contact,place=place,krishibhavan_address=address,krishibhavan_photo=photo)
        return render(request,'Admin/KrishibhavanRegistration.html',{'msg':"Registered"})
    else:
        return render(request,'Admin/KrishibhavanRegistration.html',{'districtData':districtData,"placeData":placeData,"kdata":krishibhavanData})

def delKrishibhavan(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    tbl_krishibhavan.objects.get(id=did).delete()
    return render(request,'Admin/KrishibhavanRegistration.html',{'msg':"Deleted"})

def AjaxKrishibhavan(request):
   
    kdata = tbl_krishibhavan.objects.filter(place=request.GET.get('kid'))
    return render(request,'Admin/AjaxKrishibhavan.html',{'kdata':kdata})

def ProductType(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    productTypeData=tbl_producttype.objects.all()
    if request.method=='POST':
        producttype=request.POST.get('txt_name')
        tbl_producttype.objects.create(producttype_name=  producttype)
        return render(request,'Admin/ProductType.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/ProductType.html',{'productType':productTypeData})

def delProductType(request,did):
    tbl_producttype.objects.get(id=did).delete()
    return render(request,'Admin/ProductType.html',{'msg':"Deleted"})

def editProductType(request,did):
    editData=tbl_producttype.objects.get(id=did)
    if request.method =='POST':
        producttype=request.POST.get('txt_name')
        editData.producttype_name=producttype
        editData.save()
        return render(request,'Admin/ProductType.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/ProductType.html',{'editData':editData})   

def AddProduct(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    productTypeData=tbl_producttype.objects.all()
    productData=tbl_product.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_name')
        details=request.POST.get('txt_details')
        photo=request.FILES.get('txt_photo')
        producttype=tbl_producttype.objects.get(id=request.POST.get('sel_producttype'))
        price=request.POST.get('txt_price')
        tbl_product.objects.create(product_name=name,product_details=details,product_photo=photo,product_type=producttype,product_price=price)
        return render(request,'Admin/AddProduct.html',{'msg':"Updated"})  
    else:
        return render(request,'Admin/AddProduct.html',{'productTypeData':productTypeData,'productData':productData})

def delProduct(request,did):
    tbl_product.objects.get(id=did).delete()
    return render(request,'Admin/AddProduct.html',{'msg':"Deleted"})

def AddCrop(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    
    cropData=tbl_crop.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_name')
        details=request.POST.get('txt_details')
        photo=request.FILES.get('txt_photo')
        tbl_crop.objects.create(crop_name=name,crop_details=details,crop_photo=photo)
        return render(request,'Admin/AddCrop.html',{'msg':"Inserted"})  
    else:
        return render(request,'Admin/AddCrop.html',{'cropData':cropData})


    return render(request,'Admin/AddCrop.html')

def delCrop(request,did):
    tbl_crop.objects.get(id=did).delete()
    return render(request,'Admin/AddCrop.html',{'msg':"Deleted"})

def FarmerType(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    farmertypeData=tbl_farmertype.objects.all()
    if request.method=='POST':
        farmertype=request.POST.get('txt_farmertype')
        tbl_farmertype.objects.create(farmertype_name=farmertype)
        return render(request,'Admin/FarmerType.html',{'msg':"Inserted"})  
    else:
        return render(request,'Admin/FarmerType.html')


def AddCertificates(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    certificateData=tbl_certificate.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_name')
        description=request.POST.get('txt_description')
        file=request.FILES.get('txt_file')
        requireddocuments=request.POST.get('txt_documents')
        validity=request.POST.get('txt_validity')
        renewable=request.POST.get('renew')
        tbl_certificate.objects.create(certificate_name=name,certificate_description=description,certificate_file=file,certificate_requireddocuments= requireddocuments,certificate_validity=validity, certificate_renewable=renewable)
        return render(request,'Admin/AddCertificates.html',{'msg':"Inserted"})  
    else:
        return render(request,'Admin/AddCertificates.html',{'certificateData':certificateData})

def delCertificate(request,did):
    tbl_certificate.objects.get(id=did).delete()
    return render(request,'Admin/AddCertificates.html',{'msg':"Deleted"})

def editCertificate(request,did):
    editData=tbl_certificate.objects.get(id=did)
    if request.method =='POST':
        name=request.POST.get('txt_name')
        description=request.POST.get('txt_description')
        file=request.FILES.get('txt_file')
        requireddocuments=request.POST.get('txt_documents')
        validity=request.POST.get('txt_validity')
        renewable=request.POST.get('renew')
        editData.certificate_name=name
        editData.certificate_description=description
        editData.certificate_file=file
        editData.certificate_requireddocuments= requireddocuments
        editData.certificate_validity=validity
        editData.certificate_renewable=renewable
        editData.save()
        return render(request,'Admin/AddCertificates.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/AddCertificates.html',{'editData':editData})  

def AddSubsidies(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    subsidyData=tbl_subsidies.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_name')
        description=request.POST.get('txt_description')
        file=request.FILES.get('txt_file')
        requireddocuments=request.POST.get('txt_documents')
        startdate=request.POST.get('txt_startdate')
        enddate=request.POST.get('txt_enddate')
        tbl_subsidies.objects.create(subsidy_name=name,subsidy_description=description,subsidy_file=file,subsidy_requireddocuments= requireddocuments,subsidy_startdate=startdate,subsidy_enddate=enddate)
        return render(request,'Admin/AddSubsidies.html',{'msg':"Inserted"})  
    else:
        return render(request,'Admin/AddSubsidies.html',{'subsidyData':subsidyData})

def delSubsidies(request,did):
    tbl_subsidies.objects.get(id=did).delete()
    return render(request,'Admin/AddSubsidies.html',{'msg':"Deleted"})

def editSubsidies(request,did):
    editData=tbl_subsidies.objects.get(id=did)
    if request.method =='POST':
        name=request.POST.get('txt_name')
        description=request.POST.get('txt_description')
        file=request.FILES.get('txt_file')
        requireddocuments=request.POST.get('txt_documents')
        startdate=request.POST.get('txt_startdate')
        enddate=request.POST.get('txt_enddate')
        editData.subsidy_name=name
        editData.subsidy_description=description
        editData.subsidy_file=file
        editData.subsidy_requireddocuments= requireddocuments
        editData.subsidy_startdate=startdate
        editData.subsidy_enddate=enddate
        editData.save()
        return render(request,'Admin/AddSubsidies.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/AddSubsidies.html',{'editData':editData})  

def DocType(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    docTypeData=tbl_doctype.objects.all()
    if request.method=='POST':
        doctype=request.POST.get('txt_name')
        tbl_doctype.objects.create(doctype_name= doctype)
        return render(request,'Admin/DocType.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/DocType.html',{'docTypeData':docTypeData})  

def delDocType(request,did):
    tbl_doctype.objects.get(id=did).delete()
    return render(request,'Admin/DocType.html',{'msg':"Deleted"})

def editDocType(request,did):
    editData=tbl_doctype.objects.get(id=did)
    if request.method =='POST':
        doctype=request.POST.get('txt_name')
        editData.doctype_name=doctype
        editData.save()
        return render(request,'Admin/DocType.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/DocType.html',{'editData':editData}) 


def requireddocuments(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    certificateData=tbl_certificate.objects.get(id=did)
    docTypeData=tbl_doctype.objects.all()
    if request.method=='POST':
        doctype=tbl_doctype.objects.get(id=request.POST.get('sel_doctype'))
        tbl_certificatedoc.objects.create(doctype=doctype,certificate=certificateData)
        return render(request,'Admin/AddDocs.html',{'msg':"Inserted","did":did})
    else:
        return render(request,'Admin/AddDocs.html',{'docTypeData':docTypeData,"did":did}) 

def subsidyrequireddocuments(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    subsidyData=tbl_subsidies.objects.get(id=did)
    docTypeData=tbl_doctype.objects.all()
    if request.method=='POST':
        doctype=tbl_doctype.objects.get(id=request.POST.get('sel_doctype'))
        tbl_certificatedoc.objects.create(doctype=doctype,subsidies=subsidyData)
        return render(request,'Admin/AddSubsidyDocs.html',{'msg':"Inserted","did":did})
    else:
        return render(request,'Admin/AddSubsidyDocs.html',{'docTypeData':docTypeData,"did":did}) 

def ViewCrop(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    cropData=tbl_crop.objects.all()
    return render(request,'Admin/ViewCrop.html',{'cropData':cropData})


def addDocumentary(request,cid):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    crop=tbl_crop.objects.get(id=cid)
    file=request.FILES.get('txt_documentary')
    if request.method=='POST':
        tbl_documentary.objects.create(documentary_file=file,crop=crop)
        return render(request,'Admin/AddDocumentary.html',{'msg':"Inserted","cid":cid})
    else:
        return render(request,'Admin/AddDocumentary.html',{'crop':crop,"cid":cid}) 


        
def AddSoiltest(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    
    soilData=tbl_soiltest.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_name')
        details=request.POST.get('txt_address')
       
        tbl_soiltest.objects.create(soiltest_title=name,soiltest_description=details)
        return render(request,'Admin/AddSoiltest.html',{'msg':"Inserted"})  
    else:
        return render(request,'Admin/AddSoiltest.html',{'soilData':soilData})

def RequestType(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    requestTypeData=tbl_requesttype.objects.all()
    if request.method=='POST':
        requesttype=request.POST.get('txt_name')
        tbl_requesttype.objects.create(requesttype_name=requesttype)
        return render(request,'Admin/RequestType.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/RequestType.html',{'requestTypeData':requestTypeData})  

def delRequestType(request,did):
    tbl_requesttype.objects.get(id=did).delete()
    return render(request,'Admin/RequestType.html',{'msg':"Deleted"})

def editRequestType(request,did):
    editData= tbl_requesttype.objects.get(id=did)
    if request.method =='POST':
        requestType=request.POST.get('txt_name')
        editData.requesttype_name=requestType
        editData.save()
        return render(request,'Admin/RequestType.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/RequestType.html',{'editData':editData}) 


def Logout(request):
    del request.session["aid"]
    return redirect("Guest:Login")

def ViewFeedBack(request):
    feedbackData=tbl_feedback.objects.all()
    return render(request,'Admin/ViewFeedback.html',{'feedbackData':feedbackData})












     








 


    



    



















    







    




      












    









    
        