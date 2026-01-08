from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import Product, Category
import csv
import io

def product_list(request):
    products = Product.objects.all().select_related('category')
    return render(request, 'product_list.html', {'products': products})

def product_download_template(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="product_import_template.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['category', 'name', 'sku', 'price', 'stock_quantity', 'description'])
    writer.writerow(['Electronics', 'Example Product', 'E001', '10000', '100', 'Example Description'])
    
    return response

def product_import(request):
    if request.method == 'POST':
        csv_file = request.FILES.get('csv_file')
        if not csv_file:
            messages.error(request, '파일을 선택해주세요.')
            return render(request, 'product_import.html')
            
        if not csv_file.name.endswith('.csv'):
            messages.error(request, 'CSV 파일만 업로드 가능합니다.')
            return render(request, 'product_import.html')
            
        try:
            # decode utf-8-sig to handle BOM if present, typically from Excel
            decoded_file = csv_file.read().decode('utf-8-sig').splitlines()
            reader = csv.DictReader(decoded_file)
            
            success_count = 0
            for row in reader:
                category_name = row.get('category').strip()
                category, _ = Category.objects.get_or_create(name=category_name)
                
                Product.objects.create(
                    category=category,
                    name=row.get('name'),
                    sku=row.get('sku'),
                    price=row.get('price'),
                    stock_quantity=row.get('stock_quantity', 0),
                    description=row.get('description', '')
                )
                success_count += 1
                
            messages.success(request, f'{success_count}개의 상품이 성공적으로 등록되었습니다.')
            return redirect('product_list')
            
        except Exception as e:
            messages.error(request, f'업로드 중 오류가 발생했습니다: {str(e)}')
            
    return render(request, 'product_import.html')
