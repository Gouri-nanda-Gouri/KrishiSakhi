from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from Krishibhavan.models import *
from FieldOfficer.models import *
from Farmer.models import *
from datetime import datetime
from django.http import HttpResponse
from django.template.loader import render_to_string
import os
from django.template.loader import get_template
from xhtml2pdf import pisa


def Krishibhavan(request):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    return render(request,'Admin/Krishibhavan.html')

def MyProfile(request):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_krishibhavan.objects.get(id=request.session['kid'])
  return render(request,'Krishibhavan/MyProfile.html',{'krishibhavandata':user})

def HomePage(request):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  return render(request,'Krishibhavan/Homepage.html')

def EditProfile(request):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_krishibhavan.objects.get(id=request.session['kid'])
  if request.method=="POST":
    name=request.POST.get('txt_name')
    email=request.POST.get('txt_email')
    contact=request.POST.get('txt_contact')
    address=request.POST.get('txt_address')
    user.krishibhavan_name=name
    user.krishibhavan_email=email
    user.krishibhavan_contact=contact
    user.krishibhavan_address=address
    user.save()
    return render(request,'Krishibhavan/EditProfile.html',{'msg':"Updated"})
  else:
    return render(request,'Krishibhavan/EditProfile.html',{'krishibhavandata':user})

def FieldOfficerRegistration(request):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  krishibhavan=tbl_krishibhavan.objects.get(id=request.session['kid'])
  FieldOfficerData=tbl_fieldofficer.objects.all()
  if request.method=='POST':
    name=request.POST.get('txt_name')
    email=request.POST.get('txt_email')
    password=request.POST.get('txt_password')
    contact=request.POST.get('txt_contact')
    address=request.POST.get('txt_address')
    photo=request.FILES.get('txt_photo')
    proof=request.FILES.get('txt_proof')
    doj=request.POST.get('txt_doj')
        
    tbl_fieldofficer.objects.create(fieldofficer_name=name,fieldofficer_email=email,fieldofficer_password=password,fieldofficer_contact=contact,fieldofficer_address=address,fieldofficer_photo=photo,fieldofficer_proof=proof,fieldofficer_doj=doj,krishibhavan=krishibhavan)
    return render(request,'Krishibhavan/FieldOfficerRegistration.html',{'msg':"Registered"})
  else:
    return render(request,'Krishibhavan/FieldOfficerRegistration.html',{"kdata":FieldOfficerData})

def NurseryList(request):
  if 'kid' not in request.session:
        return redirect('Guest:Login')

        NurseryData=tbl_nursery.objects.all()
        return render(request,'Krishibhavan/NurseryList.html',{'NurseryData':NurseryData})

def Accept(request,aid):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    accNusery=tbl_nursery.objects.get(id=aid)
    accNusery.nursery_status=1
    accNusery.save()
    return render(request,'Krishibhavan/NurseryList.html',{'msg':"Approved"})
     

def Reject(request,rid):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  delNursery=tbl_nursery.objects.get(id=rid)
  delNursery.nursery_status=2
  delNursery.save()
  return render(request,'Krishibhavan/NurseryList.html',{'msg':"Rejected"})

def FarmerVerification(request):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  typeData=tbl_farmertype.objects.filter(id=1)
  farmerData=tbl_farmer.objects.filter(farmertype__in =typeData)
  return render(request,'Krishibhavan/FarmerVerification.html',{'farmerData':farmerData})

def FarmerAccept(request,fid):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    accFarmer=tbl_farmer.objects.get(id=fid)
    accFarmer.farmer_status=1
    accFarmer.save()
    return render(request,'Krishibhavan/FarmerVerification.html',{'msg':"Approved"})


def FarmerReject(request,mid):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  delFarmer=tbl_farmer.objects.get(id=mid)
  delFarmer.farmer_status=2
  delFarmer.save()
  return render(request,'Krishibhavan/FarmerVerification.html',{'msg':"Rejected"})

def GroupFarmerVerification(request):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  typeData=tbl_farmertype.objects.filter(id=4)
  farmerData=tbl_farmer.objects.filter(farmertype__in =typeData)
  return render(request,'Krishibhavan/GroupFarmerVerification.html',{'farmerData':farmerData})

def GroupFarmerAccept(request,fid):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    accFarmer=tbl_farmer.objects.get(id=fid)
    accFarmer.farmer_status=1
    accFarmer.save()
    return render(request,'Krishibhavan/GroupFarmerVerification.html',{'msg':"Approved"})


def GroupFarmerReject(request,mid):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  delFarmer=tbl_farmer.objects.get(id=mid)
  delFarmer.farmer_status=2
  delFarmer.save()
  return render(request,'Krishibhavan/GroupFarmerVerification.html',{'msg':"Rejected"})

def LandOwnerVerification(request):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  typeData=tbl_farmertype.objects.filter(id=1)
  farmerData=tbl_farmer.objects.filter(farmertype__in =typeData)
  return render(request,'Krishibhavan/LandOwnerVerification.html',{'farmerData':farmerData})

def LandOwnerFarmerAccept(request,fid):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    accFarmer=tbl_farmer.objects.get(id=fid)
    accFarmer.farmer_status=1
    accFarmer.save()
    return render(request,'Krishibhavan/LandOwnerVerification.html',{'msg':"Approved"})


def LandOwnerFarmerReject(request,mid):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  delFarmer=tbl_farmer.objects.get(id=mid)
  delFarmer.farmer_status=2
  delFarmer.save()
  return render(request,'Krishibhavan/LandOwnerVerification.html',{'msg':"Rejected"})

def TenantFarmerVerification(request):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  typeData=tbl_farmertype.objects.filter(id=2)
  farmerData=tbl_farmer.objects.filter(farmertype__in =typeData)
  return render(request,'Krishibhavan/TenantFarmerVerification.html',{'farmerData':farmerData})

def TenantFarmerAccept(request,fid):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    accFarmer=tbl_farmer.objects.get(id=fid)
    accFarmer.farmer_status=1
    accFarmer.save()
    return render(request,'Krishibhavan/TenantFarmerVerification.html',{'msg':"Approved"})


def TenantFarmerReject(request,mid):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  delFarmer=tbl_farmer.objects.get(id=mid)
  delFarmer.farmer_status=2
  delFarmer.save()
  return render(request,'Krishibhavan/TenantFarmerVerification.html',{'msg':"Rejected"})


def GovtLandHolderVerification(request):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  typeData=tbl_farmertype.objects.filter(id=3)
  farmerData=tbl_farmer.objects.filter(farmertype__in =typeData)
  return render(request,'Krishibhavan/GovtLandHolderVerification.html',{'farmerData':farmerData})

def GovtLandHolderFarmerAccept(request,fid):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    accFarmer=tbl_farmer.objects.get(id=fid)
    accFarmer.farmer_status=1
    accFarmer.save()
    return render(request,'Krishibhavan/GovtLandHolderVerification.html',{'msg':"Approved"})


def GovtLandHolderFarmerReject(request,mid):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  delFarmer=tbl_farmer.objects.get(id=mid)
  delFarmer.farmer_status=2
  delFarmer.save()
  return render(request,'Krishibhavan/GovtLandHolderVerification.html',{'msg':"Rejected"})


def ViewApplications(request):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    krishi = tbl_krishibhavan.objects.get(id=request.session['kid'])
    applyData = tbl_apply.objects.filter(krishibhavan=krishi)
    return render(request,'Krishibhavan/ViewApplications.html',{'applyData':applyData})

def ApplicationReview(request, aid):
    if 'kid' not in request.session:
        return redirect('Guest:Login')

    # Get logged-in Krishibhavan
    krishi = tbl_krishibhavan.objects.get(id=request.session['kid'])

    # Get selected application (only belonging to this Krishibhavan)
    applyData = tbl_apply.objects.get(id=aid, krishibhavan=krishi)

    # Get all uploaded documents for this application
    applyDocs = tbl_applydoc.objects.filter(apply=applyData)

    # Handle Decision Submission
    if request.method == "POST":

        decision = request.POST.get("decision")
        remarks = request.POST.get("remarks")

        if decision == "approve":
            applyData.application_status = 1
            applyData.application_remarks = remarks

        elif decision == "reject":
            if not remarks:
                return render(request, 'Krishibhavan/ApplicationReview.html', {
                    'applyData': applyData,
                    'applyDocs': applyDocs,
                    'error': "Rejection reason is required."
                })

            applyData.application_status = 2
            applyData.remarks = remarks

        applyData.save()

        return redirect('Krishibhavan:ViewApplications')

    return render(request, 'Krishibhavan/ApplicationReview.html', {
        'applyData': applyData,
        'applyDocs': applyDocs
    })


def ApplicationApprove(request,fid):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    accFarmer=tbl_apply.objects.get(id=fid)
    accFarmer.application_status=1
    accFarmer.save()
    return render(request,'Krishibhavan/ApplicationReview.html',{'fid':fid,'msg':"Application Approved"})

def ApplicationReject(request,mid):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  delFarmer=tbl_apply.objects.get(id=mid)
  delFarmer.application_status=2
  delFarmer.save()
  return render(request,'Krishibhavan/ApplicationReview.html')

def CertificateDocument(request,fid):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  applyData = tbl_apply.objects.get(id=fid)
  now=datetime.now()
  current_date = now.date()
  return render(request,'Krishibhavan/CertificateDocument.html',{'applyData':applyData,'current_date':current_date})

def download_certificate(request, fid):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    applyData = tbl_apply.objects.get(id=fid)
    current_date = datetime.now().date()

    template = get_template("Krishibhavan/CertificateDocument.html")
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


def ViewRequest(request):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    krishi = tbl_krishibhavan.objects.get(id=request.session['kid'])
    requestData=tbl_request.objects.filter(krishibhavan=krishi)
    return render(request,'Krishibhavan/ViewRequest.html',{'requestData':requestData})


def AcceptRequest(request,rid):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    accRequest=tbl_request.objects.get(id=rid)
    accRequest.request_status=1
    accRequest.save()
    return render(request,'Krishibhavan/ViewRequest.html',{'msg':"Approved"})


def RejectRequest(request,rid):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  rejRequest=tbl_request.objects.get(id=rid)
  rejRequest.request_status=2
  rejRequest.save()
  return render(request,'Krishibhavan/ViewRequest.html',{'msg':"Rejected"})


def AssignFieldOfficer(request,rid):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  krishi = tbl_krishibhavan.objects.get(id=request.session['kid'])
  officer = tbl_fieldofficer.objects.get(krishibhavan=krishi)
  AssignOff=tbl_request.objects.get(id=rid)
  AssignOff.fieldofficer = officer
  AssignOff.request_status=3
  AssignOff.save()
  return render(request,'Krishibhavan/ViewRequest.html',{'msg':"Field Officer Assigned"})



def ViewReport(request, rid):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    req=tbl_request.objects.get(id=rid)
    report = tbl_report.objects.filter(request=req).first()

    return render(request, "Krishibhavan/ViewReport.html", {
        "report": report,
        "request": req
    })

def ViewProductReport(request):
  if 'kid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_farmer.objects.get(id=request.session['bid'])
  requestData=tbl_productrequest.objects.filter(farmer=user)
  return render(request,'Krishibhavan/ViewProductReport.html',{'requestData':requestData})

def Logout(request):
    del request.session["kid"]
    return redirect("Guest:Login")


def ViewFieldReport(request,id):

    application = tbl_apply.objects.get(id=id)

    return render(request,"Krishibhavan/ViewFieldReport.html",
                  {"application":application})



def AssignOfficer(request, id):
    if 'kid' not in request.session:
        return redirect('Guest:Login')

    krishi = tbl_krishibhavan.objects.get(id=request.session['kid'])

    officer = tbl_fieldofficer.objects.get(krishibhavan=krishi)
    AssignOff = tbl_apply.objects.get(id=id)

    AssignOff.fieldofficer = officer
    AssignOff.application_status = 3
    AssignOff.save()
    return render(request,'Krishibhavan/ViewApplications.html',{'msg':"Field Officer Assigned"})


def AddSubsidyAmt(request,id):
    if 'kid' not in request.session:
        return redirect('Guest:Login')
    krishi = tbl_krishibhavan.objects.get(id=request.session['kid'])
    applyData = tbl_apply.objects.get(id=id)

    if request.method=="POST":
        amount=request.POST.get('txt_amount')
        description=request.POST.get('txt_desc')
        applyData.application_amount=amount
        applyData.application_description=description
        applyData.application_status = 6

        applyData.save()
        return render(request,'Krishibhavan/AddSubsidyAmt.html',{'msg':"Amount Added"})
    else:
        return render(request,'Krishibhavan/AddSubsidyAmt.html')


def AddPost(request):
    farmer=tbl_farmer.objects.get(id=request.session['kid'])
    if request.method=='POST':
        title=request.POST.get('txt_title')
        description=request.POST.get('txt_description')
        photo=request.FILES.get('txt_file')
        
        tbl_post.objects.create(post_title= title,post_description=description,post_photo=photo,farmer=farmer)
        return render(request,'Krishibhavan/AddPost.html',{'msg':"posted succesfully"})
    else:
        return render(request,'Krishibhavan/AddPost.html')



    







    
    
    