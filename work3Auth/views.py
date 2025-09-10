from django.shortcuts import render,redirect
from .forms import RegistrationForm, LoginForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

# Create your views here.
# def homepage(request):
#     return render(request,"index.html")


def register_page(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            print("Successful!!!")
            user.save()
            send_welcome(user)
            return redirect("login")
    else:
        form = RegistrationForm()

    return render(request, "register.html",{"form":form})


def login_page(request):
    if request.method == "POST":
        form = LoginForm(request,data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request,user)
                return redirect("home") 
        else:
            messages.warning(request, "Invalid username or password.")

    else:
        form = LoginForm()

        
    return render(request,"login.html",{"form":form})
     

def logout_view(request):
    logout(request)
    return redirect("home")



# Function for sending welcome mail 
from django.conf import settings
from django.core.mail import send_mail
def send_welcome(user):
    subject = f"Hello, {user.username}"
    message = f"Welcome you have signed up.\n\nThis is a test email sent from your Django application"
    from_email = settings.EMAIL_HOST_USER
    recipient_list = [user.email]

    try:
        send_mail(subject, message, from_email, recipient_list, fail_silently=False)
        print("Email sent successfully")
    except Exception as e: #server error catching
        print(f"Failed to send email: {e}")