from django.db import models
from django.utils.translation import gettext_lazy as _

class Category(models.Model):
    name = models.CharField(_("카테고리명"), max_length=100)
    description = models.TextField(_("설명"), blank=True)

    class Meta:
        verbose_name = _("카테고리")
        verbose_name_plural = _("카테고리 목록")

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, verbose_name=_("카테고리"))
    name = models.CharField(_("상품명"), max_length=200)
    sku = models.CharField(_("SKU"), max_length=50, unique=True)
    price = models.DecimalField(_("가격"), max_digits=10, decimal_places=0)
    stock_quantity = models.IntegerField(_("재고 수량"), default=0)
    description = models.TextField(_("설명"), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("상품")
        verbose_name_plural = _("상품 목록")

    def __str__(self):
        return f"{self.name} ({self.sku})"

class StockMovement(models.Model):
    MOVEMENT_TYPES = [
        ('IN', _('입고')),
        ('OUT', _('출고')),
        ('ADJ', _('조정')),
    ]

    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_("상품"))
    quantity = models.IntegerField(_("변동 수량"), help_text=_("양수는 입고, 음수는 출고"))
    movement_type = models.CharField(_("변동 유형"), max_length=3, choices=MOVEMENT_TYPES)
    reason = models.CharField(_("사유"), max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("재고 이동")
        verbose_name_plural = _("재고 이동 내역")

    def __str__(self):
        return f"{self.get_movement_type_display()} - {self.product.name} ({self.quantity})"

    def save(self, *args, **kwargs):
        # 재고 수량 자동 업데이트 로직은 여기서 처리하거나 별도 서비스 레이어에서 처리
        # 간단하게 여기서 처리 (신규 생성 시에만)
        if not self.pk:
            self.product.stock_quantity += self.quantity
            self.product.save()
        super().save(*args, **kwargs)
