from django.shortcuts import render
from .models import Payslip

def payslip_list(request):
    payslips = Payslip.objects.all().select_related('employee').order_by('-year', '-month')
    return render(request, 'payslip_list.html', {'payslips': payslips})
