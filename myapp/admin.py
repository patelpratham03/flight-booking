from django.contrib import admin
from .models import *
# Register your models here.
class showdata(admin.ModelAdmin):
    list_display = ["id","name","lastname","email","phonenumber","typeoftrip","travelclass","departurecountry","destinationcountry","datedeparture","timedeparture","datereturn","timereturn","airport","luggage","airlinename","flightnumber","adults","children","hotel","pickup","passportnumber","passportex","msg"]
admin.site.register(details_of_booking,showdata)