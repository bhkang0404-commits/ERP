from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from .models import SaleOrder, SaleOrderItem, Customer
from inventory.models import Product

def order_list(request):
    orders = SaleOrder.objects.all().select_related('customer').order_by('-created_at')
    return render(request, 'order_list.html', {'orders': orders})

def order_create(request):
    if request.method == 'POST':
        customer_id = request.POST.get('customer')
        product_ids = request.POST.getlist('product')
        quantities = request.POST.getlist('quantity')
        
        try:
            with transaction.atomic():
                customer = Customer.objects.get(id=customer_id)
                order = SaleOrder.objects.create(customer=customer)
                
                for product_id, qty in zip(product_ids, quantities):
                    if not product_id or not qty: continue
                    
                    product = Product.objects.get(id=product_id)
                    qty = int(qty)
                    
                    if product.stock_quantity < qty:
                        raise ValueError(f"재고 부족: {product.name} (현재: {product.stock_quantity})")
                        
                    SaleOrderItem.objects.create(
                        order=order,
                        product=product,
                        quantity=qty,
                        unit_price=product.price
                    )
                    
                    # Deduct Stock
                    product.stock_quantity -= qty
                    product.save()
                
                messages.success(request, f"주문 #{order.id}가 성공적으로 생성되었습니다.")
                return redirect('order_list')
                
        except Exception as e:
            messages.error(request, str(e))
    
    context = {
        'customers': Customer.objects.all(),
        'products': Product.objects.all()
    }
    return render(request, 'order_form.html', context)
