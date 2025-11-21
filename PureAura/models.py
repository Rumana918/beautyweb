from django.db import models
from django .contrib.auth.models import AbstractUser


# Create your models here.
class Customer(AbstractUser):
    mobile=models.CharField(max_length=12)

class Category(models.Model):
    cat_name=models.CharField(max_length=255, unique=True)
    about_cat=models.CharField(max_length=255)

    def __str__(self):
        return self.cat_name
    

class Product(models.Model):
    name=models.CharField(max_length=255)
    description=models.TextField()
    deatail=models.TextField()
    price=models.CharField(max_length=25)
    net_quqntity=models.CharField(max_length=150)
    brand=models.CharField(max_length=255)
    image=models.ImageField(upload_to='products_img/')
    category=models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class CartItem(models.Model):
	product = models.ForeignKey(Product, on_delete=models.CASCADE)
	quantity = models.PositiveIntegerField(default=0)
	user = models.ForeignKey(Customer, on_delete=models.CASCADE)
	date_added = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f'{self.quantity} x {self.product.name}'

class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=0)
    user = models.ForeignKey(Customer, on_delete=models.CASCADE)
    date_ordered = models.DateTimeField(auto_now_add=True)
    payment_status=models.CharField(max_length=255)
    payment_id=models.CharField(max_length=255)
    address=models.TextField()