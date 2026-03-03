from django.urls import path
from FieldOfficer import views
app_name='FieldOfficer'

urlpatterns = [
    path('HomePage/',views.HomePage,name="HomePage"),
    path('MyProfile/',views.MyProfile,name="MyProfile"),
    path('EditProfile/',views.EditProfile,name="EditProfile"),
    
    path('ViewRequest/',views.ViewRequest,name="ViewRequest"),
    path('Complete/<int:rid>',views.Complete,name="Complete"),

    path('AddReport/<int:rid>',views.AddReport,name="AddReport"),

    path('Logout/',views.Logout,name="Logout"),

    path('ViewApplications/',views.FieldOfficerApplications,name="ViewApplications"),
    path('VisitReport/<int:id>',views.FieldVisitReport,name="VisitReport"),
    

    


    
    
   
   
]