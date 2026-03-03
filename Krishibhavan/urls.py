from django.urls import path
from Krishibhavan import views


app_name='Krishibhavan'

urlpatterns = [
    path('Krishibhavan/',views.Krishibhavan,name="Krishibhavan"),
    path('MyProfile/',views.MyProfile,name="MyProfile"),
    path('HomePage/',views.HomePage,name="HomePage"),
    path('EditProfile/',views.EditProfile,name="EditProfile"),
    path('FieldOfficerRegistration/',views.FieldOfficerRegistration,name="FieldOfficerRegistration"),
    path('NurseryList/',views.NurseryList,name="NurseryList"),
    path('Accept/<int:aid>',views.Accept,name="Accept"),
    path('Reject/<int:rid>',views.Reject,name="Reject"),
    
    path('LandOwnerVerification/',views.LandOwnerVerification,name="LandOwnerVerification"),
    path('LandOwnerFarmerAccept/<int:fid>',views.LandOwnerFarmerAccept,name="LandOwnerFarmerAccept"),
    path('LandOwnerFarmerReject/<int:mid>',views.LandOwnerFarmerReject,name="LandOwnerFarmerReject"),
    
    path('TenantFarmerVerification/',views.TenantFarmerVerification,name="TenantFarmerVerification"),
    path('TenantFarmerAccept/<int:fid>',views.TenantFarmerAccept,name="TenantFarmerAccept"),
    path('TenantFarmerReject/<int:mid>',views.TenantFarmerReject,name="TenantFarmerReject"),
    
    path('GovtLandHolderVerification/',views.GovtLandHolderVerification,name="GovtLandHolderVerification"),
    path('GovtLandHolderFarmerAccept/<int:fid>',views.GovtLandHolderFarmerAccept,name="GovtLandHolderFarmerAccept"),
    path('GovtLandHolderFarmerReject/<int:mid>',views.GovtLandHolderFarmerReject,name="GovtLandHolderFarmerReject"),
    
    path('GroupFarmerVerification/',views.GroupFarmerVerification,name="GroupFarmerVerification"),
    path('GroupFarmerAccept/<int:fid>',views.GroupFarmerAccept,name="GroupFarmerAccept"),
    path('GroupFarmerReject/<int:mid>',views.GroupFarmerReject,name="GroupFarmerReject"),
    
    path('FarmerVerification/',views.FarmerVerification,name="FarmerVerification"),
    path('FarmerAccept/<int:fid>',views.FarmerAccept,name="FarmerAccept"),
    path('FarmerReject/<int:mid>',views.FarmerReject,name="FarmerReject"),

    path('ViewFarmerApplications/',views.ViewApplications,name="ViewFarmerApplications"),
    path('ApplicationReview/<int:aid>',views.ApplicationReview,name="ApplicationReview"),
    path('CertificateDocument/<int:fid>/',views.CertificateDocument,name="CertificateDocument"),
    path('certificate/download/<int:fid>/', views.download_certificate, name='download_certificate'),
    path('ApplicationApprove/<int:fid>',views.ApplicationApprove,name="ApplicationApprove"),
    path('ApplicationReject/<int:mid>',views.ApplicationReject,name="ApplicationReject"),

    path('ViewRequest/',views.ViewRequest,name="ViewRequest"),
    path('AcceptRequest/<int:rid>',views.AcceptRequest,name="AcceptRequest"),
    path('RejectRequest/<int:rid>',views.RejectRequest,name="RejectRequest"),

    path('AssignFieldOfficer/<int:rid>',views.AssignFieldOfficer,name="AssignFieldOfficer"), 
    path('ViewReport/<int:rid>/', views.ViewReport, name="ViewReport"),
    path('AddSubsidyAmt/<int:id>/', views.AddSubsidyAmt, name="AddSubsidyAmt"),

    path('ViewProductReport/',views.ViewProductReport,name="ViewProductReport"),
    path('Logout/',views.Logout,name="Logout"),
    
    path('AssignOfficer/<int:id>',views.AssignOfficer,name="AssignOfficer"),    
    path('ViewFieldReport/<int:id>',views.ViewFieldReport,name="ViewFieldReport"),    
    path('AddSubsidyAmt/',views. AddSubsidyAmt,name="AddSubsidyAmt"),

    path('AddPost/',views.AddPost, name='AddPost'),
    
]
