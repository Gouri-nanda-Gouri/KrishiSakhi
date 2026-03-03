from django.urls import path
from Farmer import views
app_name='Farmer'

urlpatterns = [

    path('HomePage/',views.HomePage,name="HomePage"),
    path('MyProfile/',views.MyProfile,name="MyProfile"),
    path('EditProfile/',views.EditProfile,name="EditProfile"),
    path('ChangePassword/',views.ChangePassword,name="ChangePassword"),
    path('ViewCertificates/',views.ViewCertificates,name="ViewCertificates"),
    path('applyCertificate/<int:cid>',views.applyCertificate,name="applyCertificate"),
    path('ViewSubsidies/',views.ViewSubsidies,name="ViewSubsidies"),
    path('ViewApplications/',views.ViewApplications,name="ViewApplications"),
    path('certificate/download/<int:fid>/', views.download_certificate, name='download_certificate'),
    path('applySubsidies/<int:sid>',views.applySubsidies,name="applySubsidies"),
    path('ViewReport/<int:id>/',views.FarmerViewReport,name="ViewReport"),
    path('ViewSubsidyAmt/<int:id>/',views.ViewSubsidyAmt,name="ViewSubsidyAmt"),
    path('ClaimSubsidy/<int:id>/',views.ClaimSubsidy,name="ClaimSubsidy"),

    path('ViewProducts/',views.ViewProducts,name="ViewProducts"),
    path('addRequest/<int:pid>',views.addRequest,name="addRequest"),
    path('AddServiceRequest/',views.AddServiceRequest,name="AddServiceRequest"),
    path('MyRequest/',views.MyRequest,name="MyRequest"),
    path('ViewCropCalender/',views.ViewCropCalender,name="ViewCropCalender"),
    path('MyPurchase/',views.MyPurchase,name="MyPurchase"),
    path("payment/<int:bid>",views.payment,name="payment"),
    path('loader/',views.loader, name='loader'),
    path('paymentsuc/',views.paymentsuc, name='paymentsuc'),
    path('Logout/',views.Logout,name="Logout"),
    path('feedback/',views.feedback, name='feedback'),
    path("delfeedback/<int:did>",views.delfeedback,name="delfeedback"),
    path('AddPost/',views.AddPost, name='AddPost'),
    
   
]