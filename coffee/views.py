from decimal import Decimal

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.db import transaction
from django.http import HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.crypto import get_random_string
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST

from .models import CartItem, Coffee, OrderItem, Pembayaran, Pesan


def home(request):
    coffees = Coffee.objects.all().order_by("name")
    query = request.GET.get("q", "").strip()
    if query:
        coffees = coffees.filter(name__icontains=query)
    return render(request, "coffee/home.html", {"coffees": coffees})


@login_required
def checkout(request):
    cart_items = CartItem.objects.filter(user=request.user).select_related("coffee")
    total = sum((item.subtotal for item in cart_items), Decimal("0.00"))
    return render(
        request,
        "coffee/checkout.html",
        {"cart_items": cart_items, "total": total},
    )


@login_required
@require_POST
def add_to_cart(request, coffee_id):
    coffee = get_object_or_404(Coffee, pk=coffee_id)
    try:
        quantity = int(request.POST.get("quantity", "1"))
    except (TypeError, ValueError):
        messages.error(request, _("Jumlah harus berupa angka."))
        return redirect("coffee:home")

    if quantity < 1:
        messages.error(request, _("Jumlah minimal adalah 1."))
        return redirect("coffee:home")

    item, created = CartItem.objects.get_or_create(
        user=request.user,
        coffee=coffee,
        defaults={"quantity": quantity},
    )
    if not created:
        item.quantity += quantity
        item.save(update_fields=["quantity"])
    messages.success(request, _("Menu ditambahkan ke keranjang."))
    return redirect("coffee:home")


@login_required
@require_POST
def update_cart(request, item_id, action):
    item = get_object_or_404(CartItem, pk=item_id, user=request.user)
    if action == "plus":
        item.quantity += 1
    elif action == "minus":
        item.quantity -= 1
    else:
        return HttpResponseNotAllowed(["POST"])

    if item.quantity <= 0:
        item.delete()
    else:
        item.save(update_fields=["quantity"])
    return redirect("coffee:checkout")


@login_required
@require_POST
def delete_cart(request, item_id):
    get_object_or_404(CartItem, pk=item_id, user=request.user).delete()
    return redirect("coffee:checkout")


@login_required
@require_POST
@transaction.atomic
def process_order(request):
    cart_items = list(
        CartItem.objects.select_for_update()
        .filter(user=request.user)
        .select_related("coffee")
    )
    if not cart_items:
        messages.error(request, _("Keranjang kosong."))
        return redirect("coffee:checkout")

    try:
        nomor_meja = int(request.POST.get("nomor_meja", ""))
        if nomor_meja < 1:
            raise ValueError
    except (TypeError, ValueError):
        messages.error(request, _("Nomor meja tidak valid."))
        return redirect("coffee:checkout")

    total = sum((item.subtotal for item in cart_items), Decimal("0.00"))
    pesanan = Pesan.objects.create(
        user=request.user,
        kode_pesan="PSN" + get_random_string(10, allowed_chars="0123456789"),
        nomor_meja=nomor_meja,
        total_bayar=total,
    )
    OrderItem.objects.bulk_create(
        [
            OrderItem(
                pesanan=pesanan,
                product=item.coffee,
                nama=item.coffee.name,
                jumlah_order=item.quantity,
                harga_saat_pesan=item.coffee.price,
            )
            for item in cart_items
        ]
    )
    CartItem.objects.filter(pk__in=[item.pk for item in cart_items]).delete()
    return redirect("coffee:pembayaran_view", kode_pesan=pesanan.kode_pesan)


@login_required
def pembayaran_view(request, kode_pesan):
    pesanan = get_object_or_404(Pesan, kode_pesan=kode_pesan, user=request.user)
    if request.method == "POST":
        metode = request.POST.get("metode")
        if metode not in Pembayaran.Metode.values:
            messages.error(request, _("Pilih metode pembayaran yang valid."))
            return redirect("coffee:pembayaran_view", kode_pesan=pesanan.kode_pesan)

        with transaction.atomic():
            pesanan = Pesan.objects.select_for_update().get(pk=pesanan.pk)
            if pesanan.status_pembayaran == Pesan.Status.LUNAS:
                messages.info(request, _("Pesanan ini sudah dibayar."))
            else:
                Pembayaran.objects.create(
                    pesanan=pesanan,
                    metode=metode,
                    jumlah_bayar=pesanan.total_bayar,
                )
                pesanan.status_pembayaran = Pesan.Status.LUNAS
                pesanan.save(update_fields=["status_pembayaran"])
                messages.success(request, _("Pembayaran demo berhasil dicatat."))
        return redirect("coffee:home")

    return render(request, "coffee/pembayaran.html", {"pesan": pesanan})


def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username", ""),
            password=request.POST.get("password", ""),
        )
        if user is not None:
            login(request, user)
            return redirect("coffee:home")
        messages.error(request, _("Username atau password salah."))
    return render(request, "coffee/login.html")


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password1 = request.POST.get("password1", "")
        password2 = request.POST.get("password2", "")
        if not username or not email or not password1:
            messages.error(request, _("Semua kolom wajib diisi."))
        elif password1 != password2:
            messages.error(request, _("Password tidak sama."))
        elif User.objects.filter(username=username).exists():
            messages.error(request, _("Username sudah digunakan."))
        elif User.objects.filter(email=email).exists():
            messages.error(request, _("Email sudah digunakan."))
        else:
            User.objects.create_user(
                username=username,
                email=email,
                password=password1,
            )
            messages.success(request, _("Registrasi berhasil. Silakan login."))
            return redirect("coffee:login")
    return render(request, "coffee/register.html")


@login_required
@require_POST
def logout_view(request):
    logout(request)
    return redirect("coffee:login")


def _is_staff(user):
    return user.is_staff


@login_required
@user_passes_test(_is_staff, login_url="coffee:home")
def chef_dashboard(request):
    orders = (
        Pesan.objects.filter(status_pembayaran=Pesan.Status.PENDING)
        .prefetch_related("items")
        .order_by("tanggal_pesan")
    )
    return render(
        request,
        "coffee/order_dashboard.html",
        {"orders": orders, "dashboard_title": _("Dashboard Chef")},
    )


@login_required
@user_passes_test(_is_staff, login_url="coffee:home")
def pramusaji_dashboard(request):
    orders = (
        Pesan.objects.filter(status_pembayaran=Pesan.Status.LUNAS)
        .prefetch_related("items")
        .order_by("tanggal_pesan")
    )
    return render(
        request,
        "coffee/order_dashboard.html",
        {"orders": orders, "dashboard_title": _("Dashboard Pramusaji")},
    )
