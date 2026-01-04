from django.shortcuts import render
from django.db.models import Sum, Count
from sales.models import SaleOrder
from inventory.models import Product

from hr.models import Employee

def dashboard(request):
    # Total Sales (Completed orders)
    total_sales = SaleOrder.objects.filter(status='COMPLETED').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    # Recent Orders
    recent_orders = SaleOrder.objects.all().order_by('-created_at')[:5]
    
    # Low Stock Products (less than 10)
    low_stock_products = Product.objects.filter(stock_quantity__lt=10)
    
    context = {
        'total_sales': total_sales,
        'recent_orders': recent_orders,
        'low_stock_products': low_stock_products,
        'order_count': SaleOrder.objects.count(),
        'product_count': Product.objects.count(),
        'employee_count': Employee.objects.count(),
    }
    return render(request, 'dashboard.html', context)
