"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core.views import dashboard
from inventory.views import product_list
from sales.views import order_list, order_create
from hr.views import employee_list
from payroll.views import payslip_list

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", dashboard, name="dashboard"),
    path("inventory/products/", product_list, name="product_list"),
    path("sales/orders/", order_list, name="order_list"),
    path("sales/orders/create/", order_create, name="order_create"),
    path("hr/employees/", employee_list, name="employee_list"),
    path("payroll/payslips/", payslip_list, name="payslip_list"),
]
