# Ex02 Django ORM Web Application
## Date: 

## AIM
 
 To develop a Django application to store and retrieve data from a Swiggy/Zomato database using Object Relational Mapping(ORM).


## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Detect changes and create migration files that describe how to modify the database schema


## PROGRAM
# models.py

from django.db import models

class Restaurant(models.Model):
    restaurant_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    cuisine = models.CharField(max_length=100)
    rating = models.FloatField()
    cost_for_two = models.IntegerField()
    # admin.py

from django.contrib import admin
from .models import Restaurant

admin.site.register(Restaurant)

 def __str__(self):
        return self.restaurant_name 
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver



## OUTPUT
<img width="1917" height="1006" alt="Screenshot 2026-12-01 010056" src="https://github.com/user-attachments/assets/a50c0366-07cf-4cee-8819-18699e903724" />

<img width="1915" height="907" alt="Screenshot 2026-12-01 010126" src="https://github.com/user-attachments/assets/49253165-1d9a-4b2c-a63c-831c0020f37a" />
<img width="1906" height="903" alt="Screenshot 2026-12-01 010146" src="https://github.com/user-attachments/assets/baaa72a7-95aa-4f13-bc49-8b3086f7e418" />
<img width="1902" height="900" alt="Screenshot 2026-12-01 010204" src="https://github.com/user-attachments/assets/906d7baa-fb86-4591-af63-43873e575560" />


## RESULT
Thus the program for creating a database using ORM hass been executed successfully
