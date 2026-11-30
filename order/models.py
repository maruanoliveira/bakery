from django.db import models
from django.db.models import Sum

# Limites de ocupação de uma faixa horária (fração da capacidade).
# Abaixo de BUSY_THRESHOLD -> "low"; a partir dele -> "busy"; a partir de PEAK_THRESHOLD -> "peak".
BUSY_THRESHOLD = 0.7
PEAK_THRESHOLD = 1.0


class BreadType(models.Model):
    """Tipo de pão (francês, integral, sovado...). Permite a equipe testar novos tipos."""

    name = models.CharField("nome", max_length=60, unique=True)
    active = models.BooleanField("ativo", default=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class TimeSlot(models.Model):
    """Faixa horária de retirada com a capacidade de pães que a padaria dá conta de entregar."""

    start = models.TimeField("início", unique=True)
    capacity = models.PositiveIntegerField("capacidade (pães)")

    class Meta:
        ordering = ["start"]

    def __str__(self):
        return self.start.strftime("%H:%M")

    def planned_breads(self, date):
        """Total de pães já previstos para esta faixa na data informada."""
        total = self.order_set.filter(date=date).aggregate(total=Sum("quantity"))["total"]
        return total or 0

    def status(self, date, extra=0):
        """Retorna "low", "busy" ou "peak". `extra` simula pães de um pedido ainda não salvo."""
        occupancy = (self.planned_breads(date) + extra) / self.capacity
        if occupancy >= PEAK_THRESHOLD:
            return "peak"
        if occupancy >= BUSY_THRESHOLD:
            return "busy"
        return "low"


class Order(models.Model):
    """Intenção de compra: quem pretende buscar quantos pães, em qual dia e faixa horária."""

    customer_name = models.CharField("nome", max_length=100)
    contact = models.CharField("contato", max_length=100, blank=True)
    date = models.DateField("data")
    time_slot = models.ForeignKey(TimeSlot, verbose_name="horário", on_delete=models.PROTECT)
    bread_type = models.ForeignKey(BreadType, verbose_name="tipo de pão", on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField("quantidade")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.customer_name} - {self.quantity}x {self.bread_type} ({self.date} {self.time_slot})"
