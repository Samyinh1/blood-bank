from django import forms
from .models import Donor, Request, BloodStock, BLOOD_GROUPS


class DonorForm(forms.ModelForm):
    class Meta:
        model = Donor
        fields = ['name', 'blood_group', 'age', 'contact', 'units_donated']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Full Name'}),
            'blood_group': forms.Select(attrs={'class': 'form-input'}),
            'age': forms.NumberInput(attrs={'class': 'form-input', 'min': 18, 'max': 65}),
            'contact': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Phone Number'}),
            'units_donated': forms.NumberInput(attrs={'class': 'form-input', 'min': 1}),
        }


class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['patient_name', 'blood_group', 'units_required', 'hospital', 'contact']
        widgets = {
            'patient_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Patient Name'}),
            'blood_group': forms.Select(attrs={'class': 'form-input'}),
            'units_required': forms.NumberInput(attrs={'class': 'form-input', 'min': 1}),
            'hospital': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Hospital Name'}),
            'contact': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Contact Number'}),
        }


class BloodStockForm(forms.Form):
    blood_group = forms.ChoiceField(choices=BLOOD_GROUPS, widget=forms.Select(attrs={'class': 'form-input'}))
    units = forms.IntegerField(min_value=0, widget=forms.NumberInput(attrs={'class': 'form-input'}))
