from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth import login
from library_app.forms import SignupForm

# Create your views here.
class SignupView(CreateView):
    template_name = "registration/signup.html"
    form_class = SignupForm
    success_url = reverse_lazy("book-list")

    def form_valid(self, form):
        user = form.save()
        login(self.request,user)
        return super().form_valid(form)