from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer_name', 'phone_number', 'address']
        widgets = {
            'customer_name': forms.TextInput(attrs={
                'placeholder': 'Your Name', 
                'class': 'input-field',
                'style':'width:100%; padding:8px; margin-bottom:10px; border-radius:5px; border:1px solid #ccc;'
            }),
            'phone_number': forms.TextInput(attrs={
                'placeholder': 'Phone Number', 
                'class': 'input-field',
                'style':'width:100%; padding:8px; margin-bottom:10px; border-radius:5px; border:1px solid #ccc;'
            }),
            'address': forms.Textarea(attrs={
                'placeholder': 'Your Address', 
                'class': 'input-field',
                'rows':3,
                'style':'width:100%; padding:8px; margin-bottom:10px; border-radius:5px; border:1px solid #ccc;'
            }),
        }
