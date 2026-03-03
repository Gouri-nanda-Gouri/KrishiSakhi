from django.shortcuts import render
from django.shortcuts import render,redirect
from Farmer.models import *
from FieldOfficer.models import *

def HomePage(request):
  if 'fid' not in request.session:
        return redirect('Guest:Login')
  return render(request,'FieldOfficer/Homepage.html')

def MyProfile(request):
  if 'fid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_fieldofficer.objects.get(id=request.session['fid'])
  return render(request,'FieldOfficer/MyProfile.html',{'fieldData':user})

def EditProfile(request):
  if 'fid' not in request.session:
        return redirect('Guest:Login')
  user=tbl_fieldofficer.objects.get(id=request.session['fid'])
  if request.method=="POST":
    name=request.POST.get('txt_name')
    email=request.POST.get('txt_email')
    contact=request.POST.get('txt_contact')
    address=request.POST.get('txt_address')
    user.fieldofficer_name=name
    user.fieldofficer_email=email
    user.fieldofficer_contact=contact
    user.fieldofficer_address=address
    user.save()
    return render(request,'FieldOfficer/EditProfile.html',{'msg':"Updated"})
  else:
    return render(request,'FieldOfficer/EditProfile.html',{'fieldData':user})


def ViewRequest(request):
    if 'fid' not in request.session:
        return redirect('Guest:Login')
    user=tbl_fieldofficer.objects.get(id=request.session['fid'])
    requestData=tbl_request.objects.filter(fieldofficer=user)
    return render(request,'FieldOfficer/ViewAssignedRequest.html',{'requestData':requestData})

def Complete(request,rid):
    if 'fid' not in request.session:
        return redirect('Guest:Login')
    accRequest=tbl_request.objects.get(id=rid)
    accRequest.request_status=4
    accRequest.save()
    return render(request,'FieldOfficer/ViewAssignedRequest.html',{'msg':"Approved"})

def AddReport(request,rid):
  if 'fid' not in request.session:
        return redirect('Guest:Login')
  requestData=tbl_request.objects.get(id=rid)
  if request.method=='POST':
        details=request.POST.get('txt_details')
        file=request.FILES.get('txt_file')
        tbl_report.objects.create(report_details=details,report_file=file,request=requestData)
        requestData.request_status = 5
        requestData.save()
        return render(request,'FieldOfficer/AddReport.html',{'msg':"Inserted"})  
  else:
        return render(request,'FieldOfficer/AddReport.html')

def Logout(request):
    del request.session["fid"]
    return redirect("Guest:Login")


def FieldOfficerApplications(request):
    if 'fid' not in request.session:
        return redirect('Guest:Login')

    officer = tbl_fieldofficer.objects.get(id=request.session['fid'])

    applications = tbl_apply.objects.filter(fieldofficer=officer)

    return render(request,'FieldOfficer/ViewApplications.html',
                  {'applications':applications})


def FieldVisitReport(request,id):

    application = tbl_apply.objects.get(id=id)

    if request.method == "POST":

        visit_date = request.POST.get("visitdate")
        insurance = request.POST.get("insurance")
        remarks = request.POST.get("remarks")

        application.field_visit_date = visit_date
        application.application_remarks = remarks

        if insurance == "1":
            application.insurance_recommended = 1
            application.application_status = 5
        else:
            application.insurance_recommended = 0
            application.application_status = 4

        application.save()

        return redirect('FieldOfficer:ViewApplications')

    return render(request,"FieldOfficer/VisitReport.html",
                  {"application":application})




   







   
