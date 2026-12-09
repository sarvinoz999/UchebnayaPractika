from django.contrib import admin
from shop.models import Orders, OrderProduct


class OrderProductInLine(admin.TabularInline):
    model = OrderProduct
    extra = 0


@admin.register(Orders)
class OrderAdmin(admin.ModelAdmin):
    def total_sum_display(self, obj):
        return obj.total_sum

    total_sum_display.short_description = "Общая сумма (руб.)"

    inlines = [OrderProductInLine]

    list_display = ["id", "order_date", "user", "total_sum_display"]

    readonly_fields = ["total_sum_display"]

    fieldsets = (
        ("Основная информация", {"fields": ['order_date', 'user']}),
        ("Сумма заказа", {"fields": ['total_sum_display']})
    )