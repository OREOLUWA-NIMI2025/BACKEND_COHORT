from django.urls import path
from .views import ListAllPostView
#from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView



urlpatterns=[
    path("list/", ListAllPostView.as_view(), name='list_post'),
]







