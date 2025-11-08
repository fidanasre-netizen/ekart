from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import TemplateView, FormView
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth import authenticate, login
from .forms import LoginForm, RegForm



# Home page
class HomeView(TemplateView):
    def get(self, request):
        return render(request, "index.html")


# Login view
class LoginView(FormView):
    def get(self, request):
        form = LoginForm()
        return render(request, "login.html", {"form": form})

    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            uname = form.cleaned_data.get("username")
            pswrd = form.cleaned_data.get("password")
            user = authenticate(request, username=uname, password=pswrd)
            if user:
                login(request, user)
                messages.success(request, f"Welcome back, {user.first_name}!")
                return redirect('customer')  # make sure this URL exists
            else:
                messages.error(request, "Incorrect username or password!")
        return render(request, "login.html", {"form": form})

class RegView(FormView):
    template_name = 'reg.html'
    form_class = RegForm
    success_url = reverse_lazy('log')

    def form_valid(self, form):
        form.save()
        messages.success(self.request, "Registration successful! Please login.")
        return super().form_valid(form)
