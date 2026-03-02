# inventory/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('inventory/', views.inventory_list, name='inventory_list'),
    path('inventory/add/', views.add_medicine, name='add_medicine'),
    path('inventory/update/<int:pk>/', views.update_medicine, name='update_medicine'),
    path('alerts/low-stock/', views.low_stock_alert, name='low_stock_alert'),
    path('alerts/expiry/', views.expiry_alert, name='expiry_alert'),
    path('pos/', views.pos_view, name='pos_view'),
    path('pos/search/', views.search_medicines, name='search_medicines'),
    path('pos/add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path('pos/process-sale/', views.process_sale, name='process_sale'),
    path('pos/clear-cart/', views.clear_cart, name='clear_cart'),
    path('sale/receipt/<int:sale_id>/', views.sale_receipt, name='sale_receipt'),
]