from django import forms


class NotificationForm(forms.Form):
    titulo = forms.CharField(max_length=120)
    texto = forms.CharField(widget=forms.Textarea)
    