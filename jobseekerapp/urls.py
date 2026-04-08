from os import name

from django.urls import path
from . import views

urlpatterns = [
    path('jobseekerhomepage/',views.jobseekerapphomepage,name='jobseekerapphomepage'),
    path('addprofile/',views.addprofile,name='addprofile'),
    path('profilelist/',views.profilelist,name='profilelist'),
]