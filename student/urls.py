from django.urls import path
from .views import reg

app_name='student'

urlpatterns = [
    path('',reg,name='reg'),
]
