from django.db import models


class Product(models.Model):
    CATEGORY_CHOICES = (
        ('book', '本'),
        ('home_appliance', '家電'),
        ('food', '食品'),
    )

    name = models.CharField(max_length=200)
    price = models.PositiveIntegerField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES,blank=True, null=True)
    image = models.ImageField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name