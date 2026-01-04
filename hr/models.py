from django.db import models
from django.utils.translation import gettext_lazy as _

class Department(models.Model):
    name = models.CharField(_("부서명"), max_length=100)
    code = models.CharField(_("부서 코드"), max_length=20, unique=True)
    description = models.TextField(_("설명"), blank=True)

    class Meta:
        verbose_name = _("부서")
        verbose_name_plural = _("부서 목록")

    def __str__(self):
        return self.name

class Employee(models.Model):
    POSITION_CHOICES = [
        ('STAFF', _('사원')),
        ('MANAGER', _('대리')),
        ('SENIOR_MANAGER', _('과장')),
        ('HEAD', _('팀장')),
        ('DIRECTOR', _('이사')),
    ]

    name = models.CharField(_("이름"), max_length=100)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, verbose_name=_("부서"))
    position = models.CharField(_("직급"), max_length=20, choices=POSITION_CHOICES, default='STAFF')
    email = models.EmailField(_("이메일"), unique=True)
    phone = models.CharField(_("전화번호"), max_length=20)
    hire_date = models.DateField(_("입사일"))
    
    # Simple salary field (for demo)
    salary = models.DecimalField(_("연봉"), max_digits=12, decimal_places=0, default=0)
    
    is_active = models.BooleanField(_("재직 여부"), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("직원")
        verbose_name_plural = _("직원 목록")

    def __str__(self):
        return f"{self.name} ({self.get_position_display()})"
