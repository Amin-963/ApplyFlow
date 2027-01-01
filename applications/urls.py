from django.urls import path
from .views import application_list
from .views import application_create
from .views import application_edit
from .views import application_delete
from .views import application_detail
urlpatterns =[
    path("",application_list,name="application_list"),
    path("create/",application_create,name="application_create"),
    path("edit/<int:application_id>/",application_edit,name="application_edit"),
    path("delete/<int:application_id>/",application_delete,name="application_delete"),
    path("detail/<int:application_id>/",application_detail,name="application_detail"),
]