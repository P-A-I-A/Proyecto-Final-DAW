from django import forms


class FormularioCheckout(forms.Form):
    nombre = forms.CharField(max_length=120)
    telefono = forms.CharField(max_length=20)
    email = forms.EmailField(required=True)
    direccion = forms.CharField(max_length=300, required=False)
    notas = forms.CharField(required=False, widget=forms.Textarea)
