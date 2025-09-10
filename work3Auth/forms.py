from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

# model-based fields widgets are declared in class meta. You can style them using Meta.widgets.
# Model-based: username, email → come from the User model → styled via Meta.widgets.

# Non-model-based: password1, password2 → extra fields provided by UserCreationForm → styled by explicitly redefining them.

class RegistrationForm(UserCreationForm):
    username = forms.CharField(
        max_length= 40,
        widget = forms.TextInput(attrs={
            "class":"form-control"})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "class":"form-control"})
            )
    password1 = forms.CharField( 
        label="Password",
        widget = forms.PasswordInput(attrs={
            "class":"form-control"})
            )
    password2 = forms.CharField(
        label="Confirm Password",
        widget = forms.PasswordInput(attrs={
            "class":"form-control"})
            )

    class Meta:
        model = User
        fields = ("username","email","password1","password2")
        
        
    

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        max_length=40, 
        widget=forms.TextInput(attrs={
            "class":"form-control"
            })
        )
    password = forms.CharField(
        max_length=40,
        widget=forms.PasswordInput(attrs={
            "class":"form-control"
            })
        )
