#urls exclusivos do aplicativo crud_base
from django.urls import path
from . import views

urlpatterns=[
    path('', views.index)
]