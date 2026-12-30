from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import CartItem, Coffee, Pembayaran, Pesan


class CoffeeOrderFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="customer",
            password="test-password-123",
        )
        self.coffee = Coffee.objects.create(
            name="Kopi Susu",
            price=Decimal("18000.00"),
            quantity=10,
        )
        self.client.force_login(self.user)

    def test_seeded_menu_is_available_from_sqlite(self):
        response = self.client.get(reverse("coffee:home"))

        self.assertEqual(response.status_code, 200)
        espresso = Coffee.objects.get(name="Espresso")
        self.assertTrue(espresso.image.startswith("https://images.unsplash.com/"))
        self.assertContains(response, "Kopi Susu Gula Aren")

    def test_menu_search_filters_database_results(self):
        response = self.client.get(reverse("coffee:home"), {"q": "Mocha"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            list(response.context["coffees"].values_list("name", flat=True)),
            ["Mocha"],
        )

    def test_language_switch_updates_homepage_to_each_supported_locale(self):
        response = self.client.post(
            reverse("set_language"),
            {"language": "en-gb", "next": reverse("coffee:home")},
        )
        self.assertEqual(response.status_code, 302)
        response = self.client.get(reverse("coffee:home"))
        self.assertContains(response, "Find your")
        self.assertContains(response, "11 selected blends")
        self.assertContains(response, "Menu results")
        self.assertEqual(response.wsgi_request.LANGUAGE_CODE, "en-gb")

        response = self.client.post(
            reverse("set_language"),
            {"language": "es-ar", "next": reverse("coffee:home")},
        )
        self.assertEqual(response.status_code, 302)
        response = self.client.get(reverse("coffee:home"))
        self.assertContains(response, "Encontrá tu")
        self.assertContains(response, "11 opciones elegidas")
        self.assertContains(response, "Opciones encontradas")
        self.assertEqual(response.wsgi_request.LANGUAGE_CODE, "es-ar")

    def test_login_error_uses_selected_language(self):
        self.client.post(
            reverse("set_language"),
            {"language": "es-ar", "next": reverse("coffee:login")},
        )

        response = self.client.post(
            reverse("coffee:login"),
            {"username": "missing", "password": "wrong"},
        )

        self.assertContains(response, "El usuario o la contraseña no son correctos.")

    def test_chef_dashboard_empty_state_uses_selected_language(self):
        chef = User.objects.create_user(
            username="chef",
            password="chef-password-123",
            is_staff=True,
        )
        self.client.force_login(chef)
        self.client.post(
            reverse("set_language"),
            {"language": "en-gb", "next": reverse("coffee:chef_dashboard")},
        )

        response = self.client.get(reverse("coffee:chef_dashboard"))

        self.assertContains(response, "Chef dashboard")
        self.assertContains(response, "No orders yet.")

    def test_customer_can_create_order_and_record_demo_payment(self):
        self.client.post(
            reverse("coffee:add_to_cart", args=[self.coffee.pk]),
            {"quantity": "2"},
        )
        response = self.client.post(
            reverse("coffee:process_order"),
            {"nomor_meja": "4"},
        )

        pesanan = Pesan.objects.get(user=self.user)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(pesanan.total_bayar, Decimal("36000.00"))
        self.assertFalse(CartItem.objects.filter(user=self.user).exists())
        self.assertEqual(pesanan.items.count(), 1)

        response = self.client.post(
            reverse("coffee:pembayaran_view", args=[pesanan.kode_pesan]),
            {"metode": Pembayaran.Metode.QRIS},
        )
        pesanan.refresh_from_db()
        self.assertEqual(response.status_code, 302)
        self.assertEqual(pesanan.status_pembayaran, Pesan.Status.LUNAS)
        self.assertEqual(pesanan.pembayaran.jumlah_bayar, Decimal("36000.00"))

    def test_empty_cart_does_not_create_order(self):
        response = self.client.post(
            reverse("coffee:process_order"),
            {"nomor_meja": "4"},
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(Pesan.objects.exists())

    def test_customer_cannot_pay_another_users_order(self):
        another_user = User.objects.create_user(
            username="another",
            password="test-password-123",
        )
        pesanan = Pesan.objects.create(
            user=another_user,
            kode_pesan="PSN1234567890",
            nomor_meja=2,
            total_bayar=Decimal("10000.00"),
        )

        response = self.client.get(
            reverse("coffee:pembayaran_view", args=[pesanan.kode_pesan]),
        )

        self.assertEqual(response.status_code, 404)
