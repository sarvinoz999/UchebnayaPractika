# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Category(models.Model):
    category = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'category'


class DopMaterial(models.Model):
    dopmaterial = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'dop_material'


class Factory(models.Model):
    factory = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'factory'


class MainMaterial(models.Model):
    main_material = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'main_material'


class Material(models.Model):
    main_material = models.ForeignKey(MainMaterial, models.DO_NOTHING, blank=True, null=True)
    dop_material = models.ForeignKey(DopMaterial, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'material'


class OrderProduct(models.Model):
    order = models.ForeignKey('Orders', models.DO_NOTHING, blank=True, null=True)
    product = models.ForeignKey('Product', models.DO_NOTHING, blank=True, null=True)
    variant = models.ForeignKey('Variant', models.DO_NOTHING, blank=True, null=True)
    quantity = models.IntegerField(blank=True, null=True)
    price_per_unit = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'order_product'


class Orders(models.Model):
    order_date = models.DateField(blank=True, null=True)
    user = models.ForeignKey('User', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'orders'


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


class Role(models.Model):
    role = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'role'


class StockItem(models.Model):
    product = models.ForeignKey(Product, models.DO_NOTHING, blank=True, null=True)
    variant = models.ForeignKey('Variant', models.DO_NOTHING, blank=True, null=True)
    quantity_for_order = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'stock_item'


class Subcategory(models.Model):
    subcategory = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'subcategory'


class User(models.Model):
    second_name = models.TextField(blank=True, null=True)
    first_name = models.TextField(blank=True, null=True)
    last_name = models.TextField(blank=True, null=True)
    login = models.TextField(blank=True, null=True)
    role = models.ForeignKey(Role, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'user'


class Variant(models.Model):
    variant = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'variant'
