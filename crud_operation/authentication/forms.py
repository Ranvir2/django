from django import forms 
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['username','email','password']
        widgets = {
            'username': forms.TextInput(attrs={
                'placeholder': 'Enter username',
                'id': 'username'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter email',
                'id': 'email'
            }),
            'password': forms.PasswordInput(attrs={
                'placeholder': 'Enter password',
                'id': 'password'
            }),
        }