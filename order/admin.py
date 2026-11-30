from django.contrib import admin

from .models import BreadType, Order, TimeSlot

# Habilita os tipos de paes disponiveis
@admin.register(BreadType)
class BreadTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "active")
    list_filter = ("active",)
    search_fields = ("name",)

# Habilita os horarios disponiveis para as intencoes de retiradas
@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ("start", "capacity")
    ordering = ("start",)

# Habilita a visualizacao das intencoes de retirada
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "date", "time_slot", "bread_type", "quantity", "created_at")
    list_filter = ("date", "time_slot", "bread_type")
    search_fields = ("customer_name", "contact")
    date_hierarchy = "date"
