from django.db import models


# Create your models here.
class Modern(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.CharField(max_length=255)
    image = models.ImageField(upload_to='static/images/')

    def __str__(self):
        return self.name


class Explore(models.Model):
    title = models.CharField(max_length=255, unique=False)
    description = models.CharField(max_length=255, unique=False)
    image = models.ImageField(upload_to='static/images/')
    name = models.CharField(max_length=255)
    price = models.FloatField()

    def __str__(self):
        return self.title


class Choose(models.Model):
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    image = models.FileField(upload_to='static/images/', blank=True, null=True)
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Help(models.Model):
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    detail = models.TextField()
    image = models.ImageField(upload_to='static/images/')

    def __str__(self):
        return self.title


class Popular(models.Model):
    name = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    image = models.ImageField(upload_to='static/images/')

    def __str__(self):
        return self.name


class Testimonial(models.Model):
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    image = models.ImageField(upload_to='static/images/', blank=True, null=True)

    def __str__(self):
        return self.title


class BlogPost(models.Model):
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    img = models.ImageField(upload_to='static/images/')

    def __str__(self):
        return self.title


class Shop(models.Model):
    name = models.CharField(max_length=255)
    price = models.FloatField()
    image = models.ImageField(upload_to='static/images/')

    def __str__(self):
        return self.name


class About(models.Model):
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    image = models.ImageField(upload_to='static/images/')

    def __str__(self):
        return self.title


class Team(models.Model):
    name = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    image = models.ImageField(upload_to='static/images/')

    def __str__(self):
        return self.name


class Item(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='static/images/')
    author = models.CharField(max_length=255)

    def __str__(self):
        return self.title


class Product(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='static/images/')
    price = models.FloatField()

    def __str__(self):
        return self.name
