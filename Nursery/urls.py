from django.urls import path
from Nursery import views
app_name='Nursery'

urlpatterns = [
    path('HomePage/',views.HomePage,name="HomePage"),
    path('MyProfile/',views.MyProfile,name="MyProfile"),
    path('EditProfile/',views.EditProfile,name="EditProfile"),
    path('ChangePassword/',views.ChangePassword,name="ChangePassword"),
    path('ViewProducts/',views.ViewProducts,name="ViewProducts"),
    path('AddStock/<int:pid>',views.AddStock,name="AddStock"),
    path('delStock/<int:did>',views.delStock,name="delStock"),
    path('editStock/<int:pid>/<int:did>',views.editStock,name="editStock"),
    path('ViewRequest/',views.ViewRequest,name="ViewRequest"),
    path('ApproveRequest/<int:rid>',views.ApproveRequest,name="ApproveRequest"),
    path('RejectRequest/<int:rid>',views.RejectRequest,name="RejectRequest"),
    path('Logout/',views.Logout,name="Logout"),
    
    
    
   
   
]