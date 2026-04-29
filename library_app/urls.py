from django.urls import path

from library_app import views

urlpatterns = [
    path(""),
    path("signup/",views.SignupView.as_view(),name="signup"),

]
