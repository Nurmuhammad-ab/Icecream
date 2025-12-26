from django.db import models

# Create your models here.
class Carousel(models.Model):
    name1=models.CharField(max_length=100)
    name2=models.CharField(max_length=100)
    img = models.ImageField(upload_to='Carousel/')
    text = models.TextField()
    def __str__(self):
        return self.name1
class About(models.Model):
    name=models.CharField(max_length=100)
    img= models.ImageField(upload_to='About/')
    def __str__(self):
        return self.name
class Cream(models.Model):
    name=models.CharField(max_length=100)
    text=models.TextField()
    img= models.ImageField(upload_to='Cream/')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.name
class Best(models.Model):
    name=models.CharField(max_length=100)
    text=models.TextField()
    img= models.ImageField(upload_to='Best/')
    def __str__(self):
        return self.name
class Milk(models.Model):
    name=models.CharField(max_length=100)
    img= models.ImageField(upload_to='Milk/')
    def __str__(self):
        return self.name
class Lovers(models.Model):
    name=models.CharField(max_length=100)
    img= models.ImageField(upload_to='Lovers/')
    text=models.TextField()
    def __str__(self):
        return self.name
class Most(models.Model):
    name=models.CharField(max_length=100)
    img= models.ImageField(upload_to='Most/')
    title=models.CharField(max_length=100)
    text=models.TextField()
    def __str__(self):
        return self.name
class Mijoz(models.Model):
    name=models.CharField(max_length=100)
    img= models.ImageField(upload_to='Client/')
    text=models.TextField()
    def __str__(self):
        return self.name


