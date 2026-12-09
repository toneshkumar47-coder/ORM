# Ex02 Django ORM Web Application
## Date: 06-10-2026

## AIM
To develop a Django Application to store and retrieve data from a food delivery  Database platform using Object Relational Mapping(ORM).

## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Detect changes and create migration files that describe how to modify the database schema

### STEP 5:
Execute the migration files and update the database schema to match your Django models

### STEP 6:
Create a superuser with full access rights to all models and data through the admin interface.

### STEP 7:
Apply the migration files of the created app to the database

### STEP 8:
Execute Django admin using localhost and create details for 10 entries

## PROGRAM
```
admin.py
from django.contrib import admin
from .models import FoodItems

admin.site.register(FoodItems)
from django.db import models

models.py
class FoodItems(models.Model):

    food_name = models.CharField(max_length=100)
    restaurant = models.CharField(max_length=100)
    price = models.IntegerField()
    category = models.CharField(max_length=50)
    availability = models.BooleanField(default=True)

    def __str__(self):
        return self.food_name# Create your models here.
```


## OUTPUT
![alt text](<Screenshot 2026-12-03 071202.png>)


## RESULT
Thus the program for creating food delivery Database using ORM hss been executed successfully.
