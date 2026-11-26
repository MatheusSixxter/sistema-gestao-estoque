from django import forms
from suppliers.models import Supplier

class SupplierModelForm(forms.ModelForm):

    class Meta:
        model = Supplier
        fields = ['name', 'email', 'phone', 'city' ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 
                                     'form-control'}),

            'email': forms.EmailInput(attrs={
                'class': 'form-control'}),

            'phone': forms.TextInput(attrs={
                'class': 'form-control'}),

            'city': forms.TextInput(attrs={
                'class': 'form-control'}),

        }

        labels = {
            'name': 'Nome',
            'email': 'E-mail',
            'phone': 'Telefone',
            'city': 'Cidade/UF',
        }