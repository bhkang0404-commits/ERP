from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import Employee, Department
import csv
import io
from datetime import datetime

def employee_list(request):
    employees = Employee.objects.all().select_related('department')
    return render(request, 'employee_list.html', {'employees': employees})

def employee_download_template(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="employee_import_template.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['name', 'department_code', 'position', 'email', 'phone', 'hire_date', 'salary'])
    writer.writerow(['홍길동', 'HR', 'STAFF', 'hong@example.com', '010-1234-5678', '2024-01-01', '30000000'])
    
    return response

def employee_import(request):
    if request.method == 'POST':
        csv_file = request.FILES.get('csv_file')
        if not csv_file:
            messages.error(request, '파일을 선택해주세요.')
            return render(request, 'employee_import.html')
            
        if not csv_file.name.endswith('.csv'):
            messages.error(request, 'CSV 파일만 업로드 가능합니다.')
            return render(request, 'employee_import.html')
            
        try:
            decoded_file = csv_file.read().decode('utf-8-sig').splitlines()
            reader = csv.DictReader(decoded_file)
            
            success_count = 0
            for row in reader:
                dept_code = row.get('department_code').strip()
                try:
                    department = Department.objects.get(code=dept_code)
                except Department.DoesNotExist:
                    # Optional: create department or skip. Here we skip or set null if consistent with logic.
                    # For simplicity, let's assume department must exist or set to None
                    department = None

                Employee.objects.create(
                    name=row.get('name'),
                    department=department,
                    position=row.get('position', 'STAFF'),
                    email=row.get('email'),
                    phone=row.get('phone'),
                    hire_date=row.get('hire_date'), # Format expected: YYYY-MM-DD
                    salary=row.get('salary', 0),
                    is_active=True
                )
                success_count += 1
                
            messages.success(request, f'{success_count}명의 직원이 성공적으로 등록되었습니다.')
            return redirect('employee_list')
            
        except Exception as e:
            messages.error(request, f'업로드 중 오류가 발생했습니다: {str(e)}')
            
    return render(request, 'employee_import.html')
