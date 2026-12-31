from django.urls import path
from .views import application_list
from .views import application_create
from .views import application_edit

urlpatterns =[
    path("",application_list,name="application_list"),
    path("create/",application_create,name="application_create"),
    path("create/<int:application_id>/",application_edit,name="application_edit")
]