from django.contrib import admin
from .models import Customer, SaleOrder, SaleOrderItem

class SaleOrderItemInline(admin.TabularInline):
    model = SaleOrderItem
    extra = 1

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email')
    search_fields = ('name', 'phone')

@admin.register(SaleOrder)
class SaleOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'status', 'total_amount', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('customer__name', 'id')
    inlines = [SaleOrderItemInline]
