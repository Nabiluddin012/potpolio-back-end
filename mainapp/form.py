from django import forms
from mainapp.models import ContactMessage
    

class ContactMessageForm(forms.ModelForm):
    class Meta:
        model =ContactMessage
        fields = ['fullname','phone_number','email','message']
