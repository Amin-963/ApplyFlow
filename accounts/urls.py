from django.urls import path
from .views import signup
from .views import login_view
from .views import logout_view
urlpatterns=[
    path("",signup,name="signup"),
    path("login/",login_view,name="login"),
    path("logout/",logout_view,name="logout"),
    path("signup/",signup,name="signup"),
]