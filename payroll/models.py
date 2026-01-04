from django.db import models
from django.utils.translation import gettext_lazy as _
from hr.models import Employee
from django.core.validators import MinValueValidator

class Payslip(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name=_("직원"))
    year = models.IntegerField(_("년도"), default=2025)
    month = models.IntegerField(_("월"), validators=[MinValueValidator(1), MinValueValidator(12)])
    
    # 지급 내역
    base_salary = models.DecimalField(_("기본급"), max_digits=12, decimal_places=0)
    bonus = models.DecimalField(_("상여금"), max_digits=12, decimal_places=0, default=0)
    total_payment = models.DecimalField(_("지급 총액"), max_digits=12, decimal_places=0, default=0)
    
    # 4대 보험 및 공제 내역 (2024/2025 기준 요율 적용)
    national_pension = models.DecimalField(_("국민연금"), max_digits=12, decimal_places=0, default=0, help_text="4.5%")
    health_insurance = models.DecimalField(_("건강보험"), max_digits=12, decimal_places=0, default=0, help_text="3.545%")
    long_term_care = models.DecimalField(_("장기요양보험"), max_digits=12, decimal_places=0, default=0, help_text="건강보험의 12.95%")
    employment_insurance = models.DecimalField(_("고용보험"), max_digits=12, decimal_places=0, default=0, help_text="0.9%")
    income_tax = models.DecimalField(_("소득세"), max_digits=12, decimal_places=0, default=0)
    local_income_tax = models.DecimalField(_("지방소득세"), max_digits=12, decimal_places=0, default=0, help_text="소득세의 10%")
    
    total_deduction = models.DecimalField(_("공제 총액"), max_digits=12, decimal_places=0, default=0)
    net_pay = models.DecimalField(_("실수령액"), max_digits=12, decimal_places=0, default=0)
    
    payment_date = models.DateField(_("지급일"))
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("급여 명세서")
        verbose_name_plural = _("급여 명세서 목록")
        unique_together = ['employee', 'year', 'month']

    def __str__(self):
        return f"{self.year}년 {self.month}월 - {self.employee.name}"

    def calculate_insurances(self):
        # 지급 총액 계산
        monthly_salary = self.base_salary + self.bonus
        self.total_payment = monthly_salary
        
        # 4대 보험 계산 (절사 단위 10원)
        self.national_pension = int((monthly_salary * 0.045) / 10) * 10
        self.health_insurance = int((monthly_salary * 0.03545) / 10) * 10
        self.long_term_care = int((self.health_insurance * 0.1295) / 10) * 10
        self.employment_insurance = int((monthly_salary * 0.009) / 10) * 10
        
        # 소득세 계산 (간이세액표 약식 적용 - 임의로 3% 적용 후 지방소득세 10%)
        # 실제로는 부양가족 수 등에 따라 복잡하지만 여기선 약식으로 처리
        self.income_tax = int((monthly_salary * 0.03) / 10) * 10
        self.local_income_tax = int((self.income_tax * 0.1) / 10) * 10
        
        # 공제 총액
        self.total_deduction = (
            self.national_pension + 
            self.health_insurance + 
            self.long_term_care + 
            self.employment_insurance + 
            self.income_tax + 
            self.local_income_tax
        )
        
        # 실수령액
        self.net_pay = self.total_payment - self.total_deduction

    def save(self, *args, **kwargs):
        if not self.pk or True: # 항상 재계산
             self.calculate_insurances()
        super().save(*args, **kwargs)
