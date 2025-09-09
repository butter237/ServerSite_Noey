from django.db import models

# Create your models here.
class Customer(models.Model):
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=200)
    email = models.CharField(max_length=150)
    address = models.JSONField(null=True)

class ProductCategory(models.Model):
    name = models.CharField(max_length=150)
    categories = models.ManyToManyField("shop.CartItem")


class Product(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(null=True)
    remaining_amount = models.IntegerField(default=0)
    price = models.DecimalField(max_digits=10,decimal_places=2)

class Cart(models.Model):
    customer = models.ForeignKey("shop.Customer", on_delete=models.CASCADE)
    create_date = models.DateTimeField(auto_now_add=True)
    expired_in = models.IntegerField(default=60)

class Order(models.Model):
    customer = models.ForeignKey("shop.Customer", on_delete=models.CASCADE)
    order_date = models.DateField(auto_now_add=True)
    remark = models.TextField()

class Payment(models.Model):
    order = models.ForeignKey("shop.Order", on_delete=models.CASCADE)
    payment_date = models.DateField(auto_now_add=True)
    remark = models.TextField(null=True)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    discount = models.DecimalField(max_digits=10,decimal_places=2,default=0)

class PaymentMethod(models.Model):
    payment = models.ForeignKey("shop.Payment", on_delete=models.CASCADE)
    class method(models.TextChoices):
        QR = "QR"
        CREDIT = "CREDIT"
    price = models.DecimalField(max_digits=10,decimal_places=2)

class CartItem(models.Model):
    cart = models.ForeignKey("shop.Cart",on_delete=models.PROTECT)
    product = models.ForeignKey("shop.Product",on_delete=models.PROTECT)
    amount = models.IntegerField(default=1)

class OrderItem(models.Model):
    order = models.ForeignKey("shop.Order",on_delete=models.PROTECT)
    product = models.ForeignKey("shop.Product",on_delete=models.PROTECT)
    amount = models.IntegerField(default=1)

class PaymentItem(models.Model):
    payment = models.ForeignKey("shop.Payment",on_delete=models.PROTECT)
    order_item = models.ForeignKey("shop.OrderItem",on_delete=models.PROTECT)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    discount = models.DecimalField(max_digits=10,decimal_places=2,default=0)

