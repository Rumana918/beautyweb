from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from  . models  import Customer

class CustomerSignFrm(UserCreationForm):
    username=forms.CharField(
        label=("Enter Username"),
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter username"})
    )

    first_name=forms.CharField(
        label=("Enter your first name"),
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter your first name"})
    )

    last_name=forms.CharField(
        label=("Enter your last name"),
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter your last name"})
    )

    email=forms.CharField(
        label=("Enter email"),
        widget=forms.EmailInput(attrs={"class": "form-control", "placeholder": "Enter email"})
    )

    mobile=forms.CharField(
        label=("Enter Contact number"),
        widget=forms.NumberInput(attrs={"class": "form-control", "placeholder": "Enter your contact Number"})
    )
    password1=forms.CharField(
        label=("Enter Password"),
        widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Enter Password"})
    )

    class Meta:
        model=Customer
        fields=('username','first_name','last_name','email', 'mobile')


class CustomerLoginFrm(AuthenticationForm):
    username=forms.CharField(
        label=("Enter Username"),
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter username"})
    )
    password=forms.CharField(
        label=("Enter Password"),
        widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Enter Password"})
    )
