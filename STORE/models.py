from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class REGISTERX(models.Model):
    full_name=models.CharField(max_length=50)
    email=models.EmailField(max_length=50)
    password=models.CharField(max_length=300)
    
    def __str__(self):
       return self.full_name+" "+self.password   
    

class cart_user(models.Model):
    userx=models.OneToOneField(REGISTERX,on_delete=models.CASCADE)

    def __str__(self):
        return self.userx.full_name+" "+self.userx.password        

class CART(models.Model):
    x1=models.ForeignKey(cart_user,on_delete=models.CASCADE)
    image=models.ImageField(upload_to="photos/")
    title=models.CharField(max_length=20)
    price = models.IntegerField()
    old_price = models.IntegerField()

    def __str__(self):
        return self.title
    
class rating_food(models.Model):
    user = models.ForeignKey(REGISTERX, on_delete=models.CASCADE,null=True,blank=True)
    image=models.ImageField(upload_to="photos/")
    comment=models.CharField(max_length=100)
    star=models.IntegerField()   

    def __str__(self):
        return self.comment 

class rating_sweet(models.Model):
    user = models.ForeignKey(REGISTERX, on_delete=models.CASCADE,null=True,blank=True)
    image=models.ImageField(upload_to="photos/")
    comment=models.CharField(max_length=100)
    star=models.IntegerField()
    def __str__(self):
        return self.comment         
        

class rating_drink(models.Model):
    user = models.ForeignKey(REGISTERX, on_delete=models.CASCADE,null=True,blank=True)
    image=models.ImageField(upload_to="photos/")
    comment=models.CharField(max_length=100)
    star=models.IntegerField()
    def __str__(self):
        return self.comment 

class EmailForm(models.Model):
    email=models.EmailField()
    otp=models.CharField(max_length=6)

    def __str__(self):
        return self.email+" "+self.otp  
        
class all_food(models.Model):
    image=models.ImageField(upload_to="photos/")
    title=models.CharField(max_length=20)
    price = models.IntegerField()
    old_price = models.IntegerField()

    def __str__(self):
        return self.title

class FOODS(models.Model):
    image=models.ImageField(upload_to="photos/")
    title=models.CharField(max_length=20)
    price = models.IntegerField()
    old_price = models.IntegerField()

    def __str__(self):
        return self.title


class SWEETS(models.Model):
    image=models.ImageField(upload_to="photos/")
    title=models.CharField(max_length=20)
    price = models.IntegerField()
    old_price = models.IntegerField()

    def __str__(self):
        return self.title


class DRINKS(models.Model):
    image=models.ImageField(upload_to="photos/")
    title=models.CharField(max_length=20)
    price = models.IntegerField()
    old_price = models.IntegerField()

    def __str__(self):
        return self.title
    
class contect_us(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField(max_length=50)
    mobile_no=models.CharField(max_length=10)
    massege=models.TextField()

    def __str__(self):
        return self.name

