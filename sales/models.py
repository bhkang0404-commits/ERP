from django.db import models
from django.utils.translation import gettext_lazy as _
from inventory.models import Product

class Customer(models.Model):
    name = models.CharField(_("고객명"), max_length=100)
    email = models.EmailField(_("이메일"), blank=True)
    phone = models.CharField(_("전화번호"), max_length=20)
    address = models.TextField(_("주소"), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("고객")
        verbose_name_plural = _("고객 목록")

    def __str__(self):
        return self.name

class SaleOrder(models.Model):
    STATUS_CHOICES = [
        ('PENDING', _('대기')),
        ('COMPLETED', _('완료')),
        ('CANCELLED', _('취소')),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name=_("고객"))
    status = models.CharField(_("상태"), max_length=10, choices=STATUS_CHOICES, default='PENDING')
    total_amount = models.DecimalField(_("총 판매액"), max_digits=12, decimal_places=0, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("판매 주문")
        verbose_name_plural = _("판매 주문 목록")

    def __str__(self):
        return f"Order #{self.id} - {self.customer.name}"

class SaleOrderItem(models.Model):
    order = models.ForeignKey(SaleOrder, related_name='items', on_delete=models.CASCADE, verbose_name=_("주문 번호"))
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name=_("상품"))
    quantity = models.IntegerField(_("수량"))
    unit_price = models.DecimalField(_("단가"), max_digits=10, decimal_places=0)
    subtotal = models.DecimalField(_("소계"), max_digits=12, decimal_places=0)

    class Meta:
        verbose_name = _("주문 품목")
        verbose_name_plural = _("주문 품목 내역")

    def save(self, *args, **kwargs):
        # 소계 자동 계산
        if not self.subtotal:
            self.subtotal = self.quantity * self.unit_price
        super().save(*args, **kwargs)
        
        # 주문 총액 업데이트
        self.order.total_amount = sum(item.subtotal for item in self.order.items.all())
        self.order.save()
