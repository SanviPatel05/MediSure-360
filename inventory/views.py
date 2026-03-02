# inventory/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Medicine, Sale, SaleItem
from .forms import MedicineForm
from django.utils import timezone
from datetime import timedelta
from django.http import JsonResponse
from django.db import transaction
import json


# --- Dashboard and Inventory Views ---

@login_required
def dashboard(request):
    total_medicines = Medicine.objects.count()
    low_stock_medicines = Medicine.objects.filter(quantity_in_stock__lte=10)
    low_stock_count = low_stock_medicines.count()

    thirty_days_from_now = timezone.now().date() + timedelta(days=30)
    expiring_soon_medicines = Medicine.objects.filter(
        expiry_date__lte=thirty_days_from_now
    )
    expiring_soon_count = expiring_soon_medicines.count()

    context = {
        'total_medicines': total_medicines,
        'low_stock_count': low_stock_count,
        'expiring_soon_count': expiring_soon_count,
    }
    return render(request, 'inventory/dashboard.html', context)


@login_required
def inventory_list(request):
    medicines = Medicine.objects.all().order_by('name')
    return render(request, 'inventory/inventory_list.html', {'medicines': medicines})


@login_required
def add_medicine(request):
    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inventory_list')
    else:
        form = MedicineForm()
    return render(request, 'inventory/add_medicine.html', {'form': form})


@login_required
def update_medicine(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    if request.method == 'POST':
        form = MedicineForm(request.POST, instance=medicine)
        if form.is_valid():
            form.save()
            return redirect('inventory_list')
    else:
        form = MedicineForm(instance=medicine)
    return render(request, 'inventory/update_medicine.html', {'form': form})


@login_required
def low_stock_alert(request):
    low_stock_medicines = Medicine.objects.filter(quantity_in_stock__lte=10)
    return render(request, 'inventory/low_stock_alert.html', {'medicines': low_stock_medicines})


@login_required
def expiry_alert(request):
    thirty_days_from_now = timezone.now().date() + timedelta(days=30)
    expiring_soon_medicines = Medicine.objects.filter(expiry_date__lte=thirty_days_from_now)
    return render(request, 'inventory/expiry_alert.html', {'medicines': expiring_soon_medicines})


# --- Point of Sale (POS) Views ---

@login_required
def pos_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    cart_total = 0.0

    for med_id, item_data in cart.items():
        medicine = Medicine.objects.get(id=med_id)
        subtotal = float(item_data['quantity']) * float(medicine.selling_price)
        cart_items.append({
            'id': med_id,
            'name': medicine.name,
            'quantity': item_data['quantity'],
            'price': medicine.selling_price,
            'subtotal': subtotal
        })
        cart_total += subtotal

    context = {
        'cart_items': cart_items,
        'cart_total': cart_total
    }
    return render(request, 'inventory/pos.html', context)


@login_required
def search_medicines(request):
    query = request.GET.get('query', '')
    if query:
        medicines = Medicine.objects.filter(name__icontains=query, quantity_in_stock__gt=0)[:10]
        results = [{
            'id': med.id,
            'name': f"{med.name} (Batch: {med.batch_number})",
            'stock': med.quantity_in_stock
        } for med in medicines]
        return JsonResponse(results, safe=False)
    return JsonResponse([], safe=False)


# inventory/views.py

@login_required
def add_to_cart(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        med_id = str(data.get('medicine_id'))
        try:
            quantity_to_add = int(data.get('quantity', 1))
            if quantity_to_add <= 0:
                raise ValueError("Quantity must be positive")
        except (ValueError, TypeError):
            return JsonResponse({'status': 'error', 'message': 'Invalid quantity.'}, status=400)

        cart = request.session.get('cart', {})
        medicine = get_object_or_404(Medicine, id=med_id)
        current_quantity_in_cart = cart.get(med_id, {}).get('quantity', 0)

        if medicine.quantity_in_stock < (current_quantity_in_cart + quantity_to_add):
            return JsonResponse({
                'status': 'error',
                'message': f'Not enough stock. Only {medicine.quantity_in_stock} available.'
            }, status=400)
        if med_id in cart:
            cart[med_id]['quantity'] += quantity_to_add
        else:
            cart[med_id] = {'quantity': quantity_to_add}
        request.session['cart'] = cart
        return JsonResponse({'status': 'success', 'message': 'Item(s) added to cart.'})

    return JsonResponse({'status': 'error', 'message': 'Invalid request.'}, status=400)


# inventory/views.py

@login_required
@transaction.atomic
def process_sale(request):
    if request.method == 'POST':
        cart = request.session.get('cart', {})
        if not cart:
            return redirect('pos_view')

        new_sale = Sale.objects.create(staff_member=request.user, total_amount=0)
        total_sale_amount = 0

        for med_id, item_data in cart.items():
            medicine = Medicine.objects.get(id=med_id)
            quantity_sold = item_data['quantity']

            if medicine.quantity_in_stock < quantity_sold:
                return redirect('pos_view')

            SaleItem.objects.create(
                sale=new_sale,
                medicine=medicine,
                quantity_sold=quantity_sold,
                price_at_sale=medicine.selling_price
            )
            medicine.quantity_in_stock -= quantity_sold
            medicine.save()
            total_sale_amount += quantity_sold * medicine.selling_price

        new_sale.total_amount = total_sale_amount
        new_sale.save()
        request.session['cart'] = {}
        return redirect('sale_receipt', sale_id=new_sale.transaction_id)

    return redirect('pos_view')

@login_required
def clear_cart(request):
    if 'cart' in request.session:
        del request.session['cart']
    return redirect('pos_view')

@login_required
def sale_receipt(request, sale_id):
    try:
        sale = Sale.objects.get(transaction_id=sale_id)
        sale_items = sale.items.all()
    except Sale.DoesNotExist:
        return redirect('dashboard') # Or show a 404 error

    context = {
        'sale': sale,
        'sale_items': sale_items,
    }
    return render(request, 'inventory/sale_receipt.html', context)