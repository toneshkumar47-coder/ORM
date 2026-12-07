from django.db import models

class FoodItems(models.Model):

    food_name = models.CharField(max_length=100)
    restaurant = models.CharField(max_length=100)
    price = models.IntegerField()
    category = models.CharField(max_length=50)
    availability = models.BooleanField(default=True)

    def __str__(self):
        return self.food_name# Create your models here.
