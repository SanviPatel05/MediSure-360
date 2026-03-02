from django.contrib import admin
from .models import Medicine, Sale, SaleItem

class LowStockFilter(admin.SimpleListFilter):
    """
    This class creates a custom filter in the admin sidebar for medicines
    that are low on stock, based on the is_low_stock property.
    """
    title = 'Stock Status'
    parameter_name = 'stock_status'

    def lookups(self, request, model_admin):
        return (
            ('low', 'Low Stock'),
            ('in_stock', 'In Stock'),
        )

    def queryset(self, request, queryset):
        if self.value() == 'low':
            return queryset.filter(quantity_in_stock__lte=10)
        if self.value() == 'in_stock':
            return queryset.filter(quantity_in_stock__gt=10)
        return queryset

class MedicineAdmin(admin.ModelAdmin):
    list_display = ('name', 'batch_number', 'quantity_in_stock', 'selling_price', 'expiry_date', 'is_low_stock_display')
    search_fields = ('name', 'batch_number', 'manufacturer')
    list_filter = (LowStockFilter, 'expiry_date')

    def is_low_stock_display(self, obj):
        return obj.is_low_stock
    is_low_stock_display.boolean = True
    is_low_stock_display.short_description = 'Is Low Stock?'


class SaleItemInline(admin.TabularInline):
    """
    This allows you to see the items of a sale directly on the Sale page.
    """
    model = SaleItem
    extra = 0  # Prevents showing extra empty forms for new items
    readonly_fields = ('medicine', 'quantity_sold', 'price_at_sale', 'subtotal')
    can_delete = False # You shouldn't delete sale items from a completed sale

    def subtotal(self, obj):
        return obj.subtotal()

class SaleAdmin(admin.ModelAdmin):
    list_display = ('transaction_id', 'staff_member', 'total_amount', 'timestamp')
    list_filter = ('timestamp', 'staff_member')
    search_fields = ('transaction_id', 'staff_member__username')
    readonly_fields = ('transaction_id', 'staff_member', 'total_amount', 'timestamp')
    inlines = [SaleItemInline] # Nest the SaleItems within the Sale view

    def has_add_permission(self, request):
        return False # Sales should only be created from the POS, not the admin

    def has_delete_permission(self, request, obj=None):
        return False # Disallow deleting sales to maintain records


admin.site.register(Medicine, MedicineAdmin)
admin.site.register(Sale, SaleAdmin)