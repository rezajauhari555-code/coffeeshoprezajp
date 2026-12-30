from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _


class Coffee(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=0)
    image = models.URLField(max_length=500, blank=True)

    def __str__(self):
        return self.name


class CartItem(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    coffee = models.ForeignKey(Coffee, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "coffee"],
                name="unique_user_coffee_cart",
            )
        ]

    @property
    def subtotal(self):
        return self.coffee.price * self.quantity


class Pesan(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", _("Menunggu pembayaran")
        LUNAS = "LUNAS", _("Lunas")

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    kode_pesan = models.CharField(max_length=20, unique=True)
    nomor_meja = models.PositiveIntegerField()
    total_bayar = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    tanggal_pesan = models.DateTimeField(auto_now_add=True)
    status_pembayaran = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )

    def __str__(self):
        return self.kode_pesan


class OrderItem(models.Model):
    pesanan = models.ForeignKey(Pesan, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Coffee, on_delete=models.PROTECT)
    jumlah_order = models.PositiveIntegerField(default=1)
    nama = models.CharField(max_length=255)
    harga_saat_pesan = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def sub_total(self):
        return self.jumlah_order * self.harga_saat_pesan


class Pembayaran(models.Model):
    class Metode(models.TextChoices):
        CASH = "Cash", _("Tunai")
        QRIS = "QRIS", "QRIS"
        DEBIT = "Debit", _("Debit")
        EWALLET = "E-Wallet", _("E-Wallet")

    pesanan = models.OneToOneField(
        Pesan,
        on_delete=models.CASCADE,
        related_name="pembayaran",
    )
    metode = models.CharField(max_length=20, choices=Metode.choices)
    jumlah_bayar = models.DecimalField(max_digits=12, decimal_places=2)
    tanggal_bayar = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pembayaran {self.pesanan.kode_pesan}"
