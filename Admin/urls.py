from django.urls import path
from Admin import views
from Guest.models import *
from User.models import *
from Farmer.models import *
app_name='Admin'

urlpatterns = [
    path('District/',views.District,name="District"),
    path('delDistrict/<int:did>',views.delDistrict,name="delDistrict"),
    path('editDistrict/<int:did>',views.editDistrict,name="editDistrict"),
    path('Category/',views.Category,name="Category"),
    path('delCategory/<int:did>',views.delCategory,name="delCategory"),
    path('editCategory/<int:did>',views.editCategory,name="editCategory"),
    path('AdminRegistration/',views.AdminRegistration,name="AdminRegistration"),
    path('delAdminRegistration/<int:did>',views.delAdminRegistration,name="delAdminRegistration"),
    path('editAdminRegistration/<int:did>',views.editAdminRegistration,name="editAdminRegistration"),
    path('Place/',views.Place,name="Place"),
    path('SubCategory/',views.SubCategory,name="SubCategory"),
    path('delPlace/<int:did>',views.delPlace,name="delPlace"),
    path('HomePage/',views.HomePage,name="HomePage"),
    path('ViewComplaint/',views.ViewComplaint,name="ViewComplaint"),
    path('Reply/<int:did>',views.Reply,name="Reply"),
    path('UserList/',views.UserList,name="UserList"),
    path('KrishibhavanOfficerRegistration/',views.KrishibhavanOfficerRegistration,name="KrishibhavanOfficerRegistration"),
    path('KrishibhavanRegistration/',views.KrishibhavanRegistration,name="KrishibhavanRegistration"),
    path('delKrishibhavan/<int:did>',views.delKrishibhavan,name="delKrishibhavan"),
    path('AjaxKrishibhavan/',views.AjaxKrishibhavan,name="AjaxKrishibhavan"),
    path('ProductType/',views.ProductType,name="ProductType"),
    path('delProductType/<int:did>',views.delProductType,name="delProductType"),
    path('editProductType/<int:did>',views.editProductType,name="editProductType"),
    path('AddProduct/',views.AddProduct,name="AddProduct"),
    path('delProduct/<int:did>',views.delProduct,name="delProduct"),
    path('AddCrop/',views.AddCrop,name="AddCrop"),
    path('delCrop/<int:did>',views.delCrop,name="delCrop"),
    path('FarmerType/',views.FarmerType,name="FarmerType"),
    
    path('AddCertificates/',views.AddCertificates,name="AddCertificates"),
    path('delCertificate/<int:did>',views.delCertificate,name="delCertificate"),
    path('editCertificate/<int:did>',views.editCertificate,name="editCertificate"),
    path('requireddocuments/<int:did>',views.requireddocuments,name="requireddocuments"),
    
    
    path('AddSubsidies/',views.AddSubsidies,name="AddSubsidies"),
    path('delSubsidies/<int:did>',views.delSubsidies,name="delSubsidies"),
    path('editSubsidies/<int:did>',views.editSubsidies,name="editSubsidies"),
    path('subsidyrequireddocuments/<int:did>',views.subsidyrequireddocuments,name="subsidyrequireddocuments"),

    path('DocType/',views.DocType,name="DocType"),
    path('delDocType/<int:did>',views.delDocType,name="delDocType"),
    path('editDocType/<int:did>',views.editDocType,name="editDocType"),

    path('ViewCrop/',views.ViewCrop,name="ViewCrop"),
    path('addDocumentary/<int:cid>',views.addDocumentary,name="addDocumentary"),

    path('AddSoiltest/',views.AddSoiltest,name="AddSoiltest"),

    path('RequestType/',views.RequestType,name="RequestType"),
    path('delRequestType/<int:did>',views.delRequestType,name="delRequestType"),
    path('editRequestType/<int:did>',views.editRequestType,name="editRequestType"),

    path('Logout/',views.Logout,name="Logout"),
    path('ViewFeedBack/',views.ViewFeedBack,name="ViewFeedBack"),
    

   
    

    
    
   
   
]