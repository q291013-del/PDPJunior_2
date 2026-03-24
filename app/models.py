from django.db import models


class Contact(models.Model):
    name = models.CharField()
    course = models.CharField(null=True, blank=True)
    img = models.ImageField(null=True, blank=True)
    phone_number = models.CharField()
    description = models.TextField(null=True, blank=True)


class Portfolio(models.Model):
    image = models.ImageField()
    title = models.CharField()
    user_image = models.ImageField(null=True, blank=True)
    fullname = models.CharField()

    def __str__(self):
        return self.title

class Mentors(models.Model):
    image = models.ImageField()
    title = models.CharField()
    description = models.TextField()

    def __str__(self):
        return self.title