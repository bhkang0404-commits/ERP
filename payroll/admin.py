from django.contrib import admin
from .models import Payslip

@admin.register(Payslip)
class PayslipAdmin(admin.ModelAdmin):
    list_display = ('employee', 'year', 'month', 'total_payment', 'total_deduction', 'net_pay', 'payment_date')
    list_filter = ('year', 'month', 'employee')
    search_fields = ('employee__name',)
    readonly_fields = ('total_payment', 'national_pension', 'health_insurance', 'long_term_care', 'employment_insurance', 'income_tax', 'local_income_tax', 'total_deduction', 'net_pay')
    
    fieldsets = (
        ('기본 정보', {
            'fields': ('employee', 'year', 'month', 'payment_date')
        }),
        ('지급 내역', {
            'fields': ('base_salary', 'bonus', 'total_payment')
        }),
        ('공제 내역 (자동 계산)', {
            'fields': (
                'national_pension', 
                'health_insurance', 
                'long_term_care', 
                'employment_insurance',
                'income_tax',
                'local_income_tax',
                'total_deduction'
            )
        }),
        ('최종 지급', {
            'fields': ('net_pay',)
        }),
    )
