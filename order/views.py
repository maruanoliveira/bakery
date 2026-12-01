from datetime import date as date_type

from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum
from django.shortcuts import render
from django.utils import timezone

from .forms import OrderForm
from .models import Order, TimeSlot

# Mensagem mostrada ao cliente conforme o status da faixa escolhida
MESSAGES = {
    "low": "Ótimo horário, tem pão de sobra.",
    "busy": "Horário bem procurado. Considere chegar um pouco antes.",
    "peak": "Pico de demanda nesse horário. Você pode vir mais cedo ou mais tarde, ou já pensar numa alternativa.",
}


def minutes(slot):
    """Converte o horário da faixa em minutos, para comparar distâncias."""
    return slot.start.hour * 60 + slot.start.minute


def suggest_slots(slot, date):
    """Até 3 faixas tranquilas ("low") mais próximas da faixa escolhida."""
    others = [s for s in TimeSlot.objects.exclude(pk=slot.pk) if s.status(date) == "low"]
    others.sort(key=lambda s: abs(minutes(s) - minutes(slot)))
    return others[:3]


def home(request):
    """Página principal: formulário à esquerda. Ao enviar, o pedido é salvo (mesmo em horário
    de pico) e a situação geral do dia aparece ao lado."""
    form = OrderForm(request.POST or None)
    context = {"form": form}
    if form.is_valid():
        order = form.save()
        status = order.time_slot.status(order.date)
        context.update({
            "form": OrderForm(),  # formulário limpo para um novo pedido
            "order": order,
            "status": status,
            "message": MESSAGES[status],
            # só sugere outros horários quando está cheio
            "suggestions": suggest_slots(order.time_slot, order.date) if status != "low" else [],
            # situação de cada faixa no dia escolhido
            "rows": [(slot, slot.status(order.date)) for slot in TimeSlot.objects.all()],
        })
    return render(request, "order/home.html", context)


@staff_member_required
def dashboard(request):
    """Painel da equipe: pães previstos por faixa e por tipo de pão no dia."""
    date = request.GET.get("date") or timezone.localdate().isoformat()
    date = date_type.fromisoformat(date)
    rows = [(slot, slot.planned_breads(date), slot.capacity, slot.status(date)) for slot in TimeSlot.objects.all()]
    by_bread = (
        Order.objects.filter(date=date)
        .values("bread_type__name")
        .annotate(total=Sum("quantity"))
        .order_by("-total")
    )
    return render(request, "order/dashboard.html", {"date": date, "rows": rows, "by_bread": by_bread})
