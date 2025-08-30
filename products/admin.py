from django.contrib import admin
import csv
from django.http import HttpResponse

from products.models import Product

@admin.register(Product)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "stock")
    list_filter = ("price", "stock")
    search_fields = ("name", "description")
    ordering = ("name",)

    actions = ["export_csv"]

    def export_csv(self, request, queryset):
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = 'attachment; filename="productos.csv"'

        writer = csv.writer(response)
        writer.writerow(["ID", "Nombre", "Precio", "Stock"])

        for producto in queryset:
            writer.writerow([producto.id, producto.name, producto.price, producto.stock])

        return response

    export_csv.short_description = "Exportar productos seleccionados a CSV"

