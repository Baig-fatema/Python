from django import forms

class userForm(forms.Form):
    name=forms.CharField(label='Username')
    email=forms.EmailField(label='Email')
    password=forms.CharField(label='Password')
    age=forms.IntegerField(label='Age',required=False)
    msg=forms.DateField(label='Messages',required=False,widget=forms.TextInput(attrs={'class':"form-control"}))




