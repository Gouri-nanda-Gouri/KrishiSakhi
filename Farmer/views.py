from django.shortcuts import render,redirect
from Guest.models import *
from Nursery.models import *
from Admin.models import*
from Farmer.models import *
from datetime import datetime
from django.http import HttpResponse
from django.template.loader import render_to_string
import os
from django.template.loader import get_template
from xhtml2pdf import pisa

def HomePage(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  return render(request,'Farmer/Homepage.html')

def MyProfile(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_farmer.objects.get(id=request.session['bid'])
  return render(request,'Farmer/MyProfile.html',{'farmerData':user})

def EditProfile(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_farmer.objects.get(id=request.session['bid'])
  if request.method=="POST":
    name=request.POST.get('txt_name')
    email=request.POST.get('txt_email')
    contact=request.POST.get('txt_contact')
    address=request.POST.get('txt_address')
    user.farmer_name=name
    user.farmer_email=email
    user.farmer_contact=contact
    user.farmer_address=address
    user.save()
    return render(request,'Farmer/EditProfile.html',{'msg':"Updated"})
  else:
    return render(request,'Farmer/EditProfile.html',{'farmerData':user})

def ChangePassword(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_farmer.objects.get(id=request.session['bid'])
  userdbpassword= user.farmer_password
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
        return render(request,'Farmer/ChangePassword.html',{'msg':"Password Changed"}) 
      else:
        return render(request,'Farmer/ChangePassword.html',{'msg1':"Re-Type the password correctly"})
    else:
       return render(request,'Farmer/ChangePassword.html',{'msg1':"Incorrect Password!"})
    
  return render(request,'Farmer/ChangePassword.html')

def ViewCertificates(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  certificateData=tbl_certificate.objects.all()
  docTypeData=tbl_doctype.objects.all()
  return render(request,'Farmer/ViewCertificates.html',{'certificateData':certificateData})

def applyCertificate(request, cid):
    if 'bid' not in request.session:
        return redirect('Guest:Login')
    certificate = tbl_certificate.objects.get(id=cid)
    documents = tbl_certificatedoc.objects.filter(certificate=certificate)
    farmer = tbl_farmer.objects.get(id=request.session['bid'])

    if request.method == "POST":
        apply_obj = tbl_apply.objects.create(
            farmer=farmer,
            certificate=certificate,
            krishibhavan=farmer.krishibhavan,
            application_status=0
        )

        for doc in documents:
            uploaded_file = request.FILES.get("doc_" + str(doc.id))
            if uploaded_file:
                tbl_applydoc.objects.create(
                    apply=apply_obj,
                    certificatedoc=doc,
                    applydoc_file=uploaded_file
                )

        return redirect("Farmer:ViewApplications")

    return render(request, "Farmer/ApplyCertificate.html", {"certificate": certificate,"documents": documents})

def ViewSubsidies(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  subsidyData=tbl_subsidies.objects.all()
  docTypeData=tbl_doctype.objects.all()
  return render(request,'Farmer/ViewSubsidies.html',{'subsidyData':subsidyData})

def ViewApplications(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  applyData=tbl_apply.objects.all()
  return render(request,'Farmer/ViewApplications.html',{'applyData':applyData})
  
def ViewCertificates(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  certificateData=tbl_certificate.objects.all()
  docTypeData=tbl_doctype.objects.all()
  return render(request,'Farmer/ViewCertificates.html',{'certificateData':certificateData})

def applyCertificate(request, cid):
    if 'bid' not in request.session:
        return redirect('Guest:Login')
    certificate = tbl_certificate.objects.get(id=cid)
    documents = tbl_certificatedoc.objects.filter(certificate=certificate)
    farmer = tbl_farmer.objects.get(id=request.session['bid'])

    if request.method == "POST":
        apply_obj = tbl_apply.objects.create(
            farmer=farmer,
            certificate=certificate,
            krishibhavan=farmer.krishibhavan,
            application_status=0
        )

        for doc in documents:
            uploaded_file = request.FILES.get("doc_" + str(doc.id))
            if uploaded_file:
                tbl_applydoc.objects.create(
                    apply=apply_obj,
                    certificatedoc=doc,
                    applydoc_file=uploaded_file
                )

        return redirect("Farmer:ViewApplications")

    return render(request, "Farmer/ApplyCertificate.html", {"certificate": certificate,"documents": documents})

def ViewSubsidies(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  subsidyData=tbl_subsidies.objects.all()
  docTypeData=tbl_doctype.objects.all()
  return render(request,'Farmer/ViewSubsidies.html',{'subsidyData':subsidyData})

def ViewApplications(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  applyData=tbl_apply.objects.filter(farmer=request.session['bid'])
  return render(request,'Farmer/ViewApplications.html',{'applyData':applyData})

def applySubsidies(request, sid):
    if 'bid' not in request.session:
        return redirect('Guest:Login')
    subsidy = tbl_subsidies.objects.get(id=sid)
    documents = tbl_certificatedoc.objects.filter(subsidies=subsidy)
    farmer = tbl_farmer.objects.get(id=request.session['bid'])

    if request.method == "POST":
        apply_obj = tbl_apply.objects.create(
            farmer=farmer,
            subsidy =subsidy,
            krishibhavan=farmer.krishibhavan,
            application_status=0
        )

        for doc in documents:
            uploaded_file = request.FILES.get("doc_" + str(doc.id))
            if uploaded_file:
                tbl_applydoc.objects.create(
                    apply=apply_obj,
                    certificatedoc=doc,
                    applydoc_file=uploaded_file
                )

        return redirect("Farmer:ViewApplications")

    return render(request, "Farmer/ApplySubsidies.html", {"subsidy": subsidy,"documents": documents})
  
def download_certificate(request, fid):
    if 'bid' not in request.session:
        return redirect('Guest:Login')
    applyData = tbl_apply.objects.get(id=fid)
    current_date = datetime.now().date()

    template = get_template("Farmer/CertificateDocument.html")
    html = template.render({
        "applyData": applyData,
        "current_date": current_date
    })

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="certificate_{id}.pdf"'

    pisa_status = pisa.CreatePDF(html, dest=response)

    if pisa_status.err:
        return HttpResponse("Error generating PDF")

    return response


def ViewSubsidyAmt(request, id):
    if 'fid' not in request.session:
        return redirect('Guest:Login')

    application = tbl_apply.objects.get(id=id)

    return render(request,
                  "Farmer/ViewSubsidyAmt.html",
                  {"application": application})


def ViewProducts(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  productData=tbl_stock.objects.all()
  return render(request,'Farmer/ViewProducts.html',{'productData':productData})

def addRequest(request, pid):
    if 'bid' not in request.session:
        return redirect('Guest:Login')
    productData = tbl_product.objects.get(id=pid)
    farmer = tbl_farmer.objects.get(id=request.session['bid'])

    # Get stock related to this product
    stock = tbl_stock.objects.get(product=productData)
    nursery = stock.nursery   # ✅ get nursery from stock

    if request.method == 'POST':
        productQuantity = request.POST.get('txt_quantity')

        tbl_productrequest.objects.create(
            productrequest_quantity=productQuantity,
            farmer=farmer,
            nursery=nursery,
            product=productData   # (if product field exists in productrequest)
        )

        return render(request, 'Farmer/AddRequest.html', {
            'msg': "Inserted",
            'pid': pid
        })

    else:
        return render(request, 'Farmer/AddRequest.html', {
            'productData': productData,
            'pid': pid
        })
        
def AddServiceRequest(request):
    if 'bid' not in request.session:
        return redirect('Guest:Login')
    farmer=tbl_farmer.objects.get(id=request.session['bid'])
    requestData=tbl_requesttype.objects.all()

    if request.method=="POST":
        details=request.POST.get('txt_details')
        requesttype=tbl_requesttype.objects.get(id=request.POST.get('sel_requesttype'))
        address=request.POST.get('txt_address')
        tbl_request.objects.create(request_details=details,request_address=address,requesttype=requesttype,krishibhavan=farmer.krishibhavan,farmer=farmer)
        return render(request,'Farmer/MyRequest.html',{'msg':"Request Sent"})
    else:
        return render(request,'Farmer/AddServiceRequest.html',{'requestData':requestData})

def MyRequest(request):
    if 'bid' not in request.session:
        return redirect('Guest:Login')
    farmer=tbl_farmer.objects.get(id=request.session['bid'])
    requestData=tbl_request.objects.filter(farmer=farmer)
    return render(request,'Farmer/MyRequest.html',{'requestData':requestData})

def ViewCropCalender(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')

  cropData=tbl_documentary.objects.all()
  return render(request,'Farmer/ViewCropCalender.html',{'cropData':cropData})

def MyPurchase(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_farmer.objects.get(id=request.session['bid'])
  requestData=tbl_productrequest.objects.filter(farmer=user)
  return render(request,'Farmer/MyPurchase.html',{'requestData':requestData})

def payment(request, bid):
    if 'bid' not in request.session:
        return redirect('Guest:Login')
    booking = tbl_productrequest.objects.get(id=bid)

    # ✅ Calculate total amount FIRST
    price = int(booking.product.product_price)
    quantity = booking.productrequest_quantity
    total_amount = price * quantity

    # ✅ If already paid
    if booking.productrequest_status == 3:
        return render(request, "Farmer/Payment.html", {
            "msg": "Payment already completed",
            "booking": booking,
            "total_amount": total_amount
        })

    # ✅ If payment submitted
    if request.method == "POST":
        booking.productrequest_amount = total_amount
        booking.productrequest_status = 3
        booking.save()

        return redirect("Farmer:loader")

    return render(request, "Farmer/Payment.html", {
        "booking": booking,
        "total_amount": total_amount
    })

def loader(request):
    if 'bid' not in request.session:
        return redirect('Guest:Login')
    return render(request,"Farmer/Loader.html")

def paymentsuc(request):
    if 'bid' not in request.session:
        return redirect('Guest:Login')
    return render(request,"Farmer/Paymentsuc.html")

def Logout(request):
    del request.session["bid"]
    return redirect("Guest:Login")

def feedback(request):
  if 'bid' not in request.session:
        return redirect('Guest:Login')
  farmer=tbl_farmer.objects.get(id=request.session['bid'])
  feedbackData=tbl_feedback.objects.all()
  if request.method=='POST':
    content=request.POST.get('txt_content')
    tbl_feedback.objects.create(feedback_content=content,farmer=farmer)
    return render(request,'Farmer/Feedback.html',{'msg':"feedback sent"})
  else:
        return render(request,'Farmer/Feedback.html',{'feedbackData':feedbackData})

def delfeedback(request,did):
    if 'bid' not in request.session:
        return redirect('Guest:Login')
    tbl_feedback.objects.get(id=did).delete()
    return render(request,'Farmer/Feedback.html',{'msg':"deleted"})

def AddPost(request):
    farmer=tbl_farmer.objects.get(id=request.session['bid'])
    if request.method=='POST':
        title=request.POST.get('txt_title')
        description=request.POST.get('txt_description')
        photo=request.FILES.get('txt_file')
        tbl_post.objects.create(post_title= title,post_description=description,post_photo=photo,farmer=farmer)
        return render(request,'Farmer/AddPost.html',{'msg':"feedback sent"})
    else:
        return render(request,'Farmer/AddPost.html')

def FarmerViewReport(request,id):

    application = tbl_apply.objects.get(id=id)

    return render(request,"Farmer/ViewFieldReport.html",
                  {"application":application})

def ClaimSubsidy(request, id):
    if 'bid' not in request.session:
        return redirect('Guest:Login')
    application = tbl_apply.objects.get(id=id)
    application.application_status = 7
    application.save()
    return render(request,'Farmer/ViewApplications.html',{'msg':"Subsidy Claimed"})




    












 


  





