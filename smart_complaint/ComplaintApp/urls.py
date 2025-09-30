
from django.urls import  path

from ComplaintApp.views import *

urlpatterns = [
    path('',LoginView.as_view(),name='login'),
    path('addauthority',AddAuthority.as_view(),name='addauthority'),
    path('viewauthority',ViewAuthority.as_view(),name='Viewauthority'),
    path('viewuser',ViewUser.as_view(),name='viewuser'),
    path('viewcomplaint',ViewComplaint.as_view(),name='viewcomplaint'),
    path('feedback',Feedback.as_view(),name='feedback'),
    path('home',Home.as_view(),name='home'),
    
]
