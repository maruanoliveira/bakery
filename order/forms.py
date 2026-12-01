from django import forms
from django.utils import timezone

from .models import Order


class OrderForm(forms.ModelForm):
    """Formulário para o cliente informar quando pretende buscar o pão"""

    class Meta:
        model = Order
        fields = ["customer_name", "contact", "date", "time_slot", "bread_type", "quantity"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}

    def clean_date(self):
        """Não aceita datas passadas"""
        date = self.cleaned_data["date"]
        if date < timezone.localdate():
            raise forms.ValidationError("Escolha uma data de hoje em diante.")
        return date

    def clean_quantity(self):
        """Quantidade entre 1 e 50 pães"""
        quantity = self.cleaned_data["quantity"]
        if not 1 <= quantity <= 50:
            raise forms.ValidationError("A quantidade deve ficar entre 1 e 50 pães.")
        return quantity
