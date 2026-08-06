from django.urls import path

from accounts.views import UserRegisterApiView

urlpatterns = [
    path('register/', UserRegisterApiView.as_view(), name='register'),
]
