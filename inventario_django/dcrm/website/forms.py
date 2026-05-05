from django import forms

class ClienteForm(forms.Form):
    nombre = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))
    telefono = forms.CharField(max_length=15, widget=forms.TextInput(attrs={'class': 'form-control'}))
    contrato = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    login = forms.CharField(max_length=50, widget=forms.TextInput(attrs={'class': 'form-control'}))
    clave = forms.CharField(max_length=50, widget=forms.PasswordInput(attrs={'class': 'form-control'}))