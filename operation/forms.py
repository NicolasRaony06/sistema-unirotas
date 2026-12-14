from django import forms


class NotificationForm(forms.Form):
    titulo = forms.CharField(
        max_length=120,
        widget=forms.TextInput(attrs={
            "class": "app-modal__input app-modal__input--text",
            "placeholder": "Título da notificação",
        }),
    )
    texto = forms.CharField(
        widget=forms.Textarea(attrs={
            "class": "app-modal__input app-modal__input--textarea",
            "rows": 4,
            "placeholder": "Escreva a mensagem...",
        }),
    )