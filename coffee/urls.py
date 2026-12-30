from django.urls import path

from . import views


app_name = "coffee"

urlpatterns = [
    path("", views.home, name="home"),
    path("cart/add/<int:coffee_id>/", views.add_to_cart, name="add_to_cart"),
    path("checkout/", views.checkout, name="checkout"),
    path(
        "cart/update/<int:item_id>/<str:action>/",
        views.update_cart,
        name="update_cart",
    ),
    path("cart/delete/<int:item_id>/", views.delete_cart, name="delete_cart"),
    path("orders/process/", views.process_order, name="process_order"),
    path("payment/<str:kode_pesan>/", views.pembayaran_view, name="pembayaran_view"),
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("chef/", views.chef_dashboard, name="chef_dashboard"),
    path("pramusaji/", views.pramusaji_dashboard, name="pramusaji_dashboard"),
]
