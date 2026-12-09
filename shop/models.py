# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models
from django.db.models import Sum
from datetime import date, timedelta


class Category(models.Model):
    category = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'category'

    def __str__(self):
        return self.category


class DopMaterial(models.Model):
    dopmaterial = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'dop_material'

    def __str__(self):
        return self.dopmaterial


class Factory(models.Model):
    factory = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'factory'

    def __str__(self):
        return self.factory


class MainMaterial(models.Model):
    main_material = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'main_material'

    def __str__(self):
        return self.main_material


class Material(models.Model):
    main_material = models.ForeignKey(MainMaterial, models.DO_NOTHING, blank=True, null=True)
    dop_material = models.ForeignKey(DopMaterial, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'material'

    def __str__(self):
        main = self.main_material.main_material if self.main_material else ""
        dop = self.dop_material.dopmaterial if self.dop_material else ""
        if main and dop:
            return f"{main}, {dop}"
        elif main:
            return main
        return ""


class OrderProduct(models.Model):
    order = models.ForeignKey('Orders', models.DO_NOTHING, blank=True, null=True)
    product = models.ForeignKey('Product', models.DO_NOTHING, blank=True, null=True)
    variant = models.ForeignKey('Variant', models.DO_NOTHING, blank=True, null=True)
    quantity = models.IntegerField(blank=True, null=True)
    price_per_unit = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'order_product'

    def __str__(self):
        return f"{self.product} - {self.price_per_unit} руб."


class Orders(models.Model):
    order_date = models.DateField(blank=True, null=True, verbose_name="Дата заказа")
    user = models.ForeignKey('User', models.DO_NOTHING, blank=True, null=True, verbose_name="Пользователь")

    class Meta:
        managed = False
        db_table = 'orders'
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"

    def __str__(self):
        return f"Заказ {self.id} от {self.order_date}"

    @property
    def total_sum(self):
        total_sum = 0
        for oi in self.orderproduct_set.all():
            if oi.quantity and oi.price_per_unit:
                total_sum += oi.quantity * oi.price_per_unit
        return total_sum


class Product(models.Model):
    article = models.TextField(blank=True, null=True)
    category = models.ForeignKey(Category, models.DO_NOTHING, blank=True, null=True)
    subcategory = models.ForeignKey('Subcategory', models.DO_NOTHING, blank=True, null=True)
    image = models.TextField(blank=True, null=True)
    name = models.TextField(blank=True, null=True)
    factory = models.ForeignKey(Factory, models.DO_NOTHING, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    material = models.ForeignKey(Material, models.DO_NOTHING, blank=True, null=True)
    price = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'product'

    def __str__(self):
        return self.name

    @property
    def count(self):
        total = self.stockitem_set.aggregate(total=Sum('quantity_for_order'))['total']
        return total or 0

    @property
    def count_as_word(self):
        if self.count > 5:
            return "Много"
        return "Мало"

    @property
    def bg_class(self):
        if self.count <= 3:
            return "low-stock"
        return ""

    @property
    def has_prev_month_orders(self):
        today = date.today()
        first_of_this = today.replace(day=1)
        last_of_prev = first_of_this - timedelta(days=1)
        first_of_prev = last_of_prev.replace(day=1)
        return OrderProduct.objects.filter(
            product=self,
            order__order_date__range=(first_of_prev, last_of_prev)
        ).exists()

    @property
    def discounted_price(self):
        return round(self.price * 0.75)

    @property
    def actual_price(self):
        return self.price if self.has_prev_month_orders else self.discounted_price


class Role(models.Model):
    role = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'role'

    def __str__(self):
        return self.role

class StockItem(models.Model):
    product = models.ForeignKey(Product, models.DO_NOTHING, blank=True, null=True)
    variant = models.ForeignKey('Variant', models.DO_NOTHING, blank=True, null=True)
    quantity_for_order = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'stock_item'

    def __str__(self):
        return f"{self.quantity_for_order} шт."


class Subcategory(models.Model):
    subcategory = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'subcategory'

    def __str__(self):
        return self.subcategory


class User(models.Model):
    second_name = models.TextField(blank=True, null=True)
    first_name = models.TextField(blank=True, null=True)
    last_name = models.TextField(blank=True, null=True)
    login = models.TextField(blank=True, null=True)
    role = models.ForeignKey(Role, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'user'

    def __str__(self):
        return f"{self.second_name} {self.first_name} {self.last_name}"


class Variant(models.Model):
    variant = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'variant'

    def __str__(self):
        return self.variant