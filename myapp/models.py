from django.db import models
from django.utils import timezone

# Create your models here.

class User(models.Model):
    name = models.CharField(max_length=20)
    email = models.EmailField()
    password = models.CharField(max_length=10)
    mobile = models.BigIntegerField()
    profile = models.ImageField(default="",upload_to='profile/')
    usertype = models.CharField(max_length=50,default="customer")

    def __str__(self):
        return self.name

class Product(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)

    type1 = (
        ("INDUSTRIAL","INDUSTRIAL"),
        ("RESIDENTIAL","RESIDENTIAL"),
        ("COMMERCIAL","COMMERCIAL"),
        ("LAND","LAND"),
    )
    
    type2 = (

        ("RENT","RENT"),
        ("SELL","SELL"),
        ("LEASE","LEASE")
    )
     
    stype1 = models.CharField(max_length=50,choices=type1)
    pname = models.CharField(max_length=50)
    stype2 = models.CharField(max_length=50,choices=type2)
    price = models.IntegerField()
    area = models.BigIntegerField()
    location = models.TextField()
    pimage = models.ImageField(default="",upload_to='profile/')


    def __str__(self):
        return self.pname
    
class Wishlist(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    time_now = models.DateTimeField(default=timezone.now)
    status = models.BooleanField(default=True) 

class Cart(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    time_now = models.DateTimeField(default=timezone.now)
    total = models.IntegerField()
    payment = models.BooleanField(default=False)
    status = models.BooleanField(default=True) 