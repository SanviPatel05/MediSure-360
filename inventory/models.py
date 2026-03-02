from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone
from datetime import timedelta

class Medicine(models.Model):
    name = models.CharField(max_length=100)
    manufacturer = models.CharField(max_length=100)
    batch_number = models.CharField(max_length=50, unique=True)
    location = models.CharField(max_length=50, help_text="e.g., Rack A1, Shelf B2")
    purchase_price = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    expiry_date = models.DateField()
    quantity_in_stock = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.name} (Batch: {self.batch_number})"

    # Property to check if stock is low
    @property
    def is_low_stock(self):
        # You can define "low stock" as any quantity <= 10
        return self.quantity_in_stock <= 10

    # Property to check if the medicine is nearing its expiry date
    @property
    def is_nearing_expiry(self):
        # Flag if expiry is within the next 30 days
        return timezone.now().date() >= self.expiry_date - timedelta(days=30)

class Sale(models.Model):
    """
    Represents a single sales transaction.
    """
    transaction_id = models.AutoField(primary_key=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    timestamp = models.DateTimeField(auto_now_add=True)
    staff_member = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Sale #{self.transaction_id} on {self.timestamp.strftime('%Y-%m-%d %H:%M')}"

class SaleItem(models.Model):
    """
    Represents a single item within a sale.
    Links a Medicine to a Sale with a specific quantity and price.
    """
    sale = models.ForeignKey(Sale, related_name='items', on_delete=models.CASCADE)
    medicine = models.ForeignKey(Medicine, on_delete=models.PROTECT) # Prevent deleting medicine if sold
    quantity_sold = models.PositiveIntegerField()
    price_at_sale = models.DecimalField(max_digits=10, decimal_places=2) # Price per item at time of sale

    def subtotal(self):
        return self.quantity_sold * self.price_at_sale

    def __str__(self):
        return f"{self.quantity_sold} x {self.medicine.name} in Sale #{self.sale.transaction_id}"