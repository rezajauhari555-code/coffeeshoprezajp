from django.contrib import admin

from .models import CartItem, Coffee, OrderItem, Pembayaran, Pesan


@admin.register(Coffee)
class CoffeeAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "quantity")
    search_fields = ("name",)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("nama", "jumlah_order", "harga_saat_pesan")


@admin.register(Pesan)
class PesanAdmin(admin.ModelAdmin):
    list_display = ("kode_pesan", "user", "nomor_meja", "total_bayar", "status_pembayaran")
    list_filter = ("status_pembayaran", "tanggal_pesan")
    search_fields = ("kode_pesan", "user__username")
    inlines = (OrderItemInline,)


admin.site.register(CartItem)
admin.site.register(Pembayaran)
