from django.shortcuts import render
from .models import *
# Create your views here.
def formdata(request):
    return render(request,"index.html")
def fetchdata(request):

    #form to variable data
    name=request.POST.get("name")
    lastname=request.POST.get("lastname")
    email=request.POST.get("email")
    phonenumber=request.POST.get("phonenumber")
    typeoftrip=request.POST.get("typeoftrip")
    travelclass=request.POST.get("travelclass")
    departurecountry=request.POST.get("departurecountry")
    destinationcountry=request.POST.get("destinationcountry")
    datedeparture=request.POST.get("datedeparture")
    timedeparture=request.POST.get("timedeparture")
    datereturn=request.POST.get("datereturn")
    timereturn=request.POST.get("timereturn")
    airport=request.POST.get("airport")
    luggage=request.POST.get("luggage")
    airlinename=request.POST.get("airlinename")
    flightnumber=request.POST.get("flightnumber")
    adults=request.POST.get("adults")
    children=request.POST.get("children")
    hotel=request.POST.get("hotel")
    pickup=request.POST.get("pickup")
    passportnumber=request.POST.get("passportnumber")
    passportex=request.POST.get("passportex")
    msg=request.POST.get("msg")

    print("Name :",name)
    print("Lastname :",lastname)
    print("Email :",email)
    print("Phonenumber :",phonenumber)
    print("Typeoftrip :",typeoftrip)
    print("Travelclass :",travelclass)
    print("Departurecountry :",departurecountry)
    print("Destinationcountry :",destinationcountry)
    print("Datedeparture :",datedeparture)
    print("Timedeparture :",timedeparture)
    print("Datereturn :",datereturn)
    print("Timereturn :",timereturn)
    print("Airport :",airport)
    print("Luggage :",luggage)
    print("Airlinename :",airlinename)
    print("Flightnumber :",flightnumber)
    print("Adults :",adults)
    print("Children :",children)
    print("Hotel :",hotel)
    print("Pickup :",pickup)
    print("Passportnumber :",passportnumber)
    print("Passportex :",passportex)
    print("Msg :",msg)

    context={
        "name":name,
        "lastname":lastname,
        "email":email,
        "phonenumber":phonenumber,
        "typeoftrip":typeoftrip,
        "travelclass":travelclass,
        "departurecountry":departurecountry,
        "destinationcountry":destinationcountry,
        "datedeparture":datedeparture,
        "timedeparture":timedeparture,
        "datereturn":datereturn,
        "timereturn":timereturn,
        "airport":airport,
        "luggage":luggage,
        "airlinename":airlinename,
        "flightnumber":flightnumber,
        "adults":adults,
        "children":children,
        "hotel":hotel,
        "pickup":pickup,
        "passportnumber":passportnumber,
        "passportex":passportex,
        "msg":msg
    }
    insertquery=details_of_booking(name=name,lastname=lastname,email=email,phonenumber=phonenumber,typeoftrip=typeoftrip,travelclass=travelclass,departurecountry=departurecountry,destinationcountry=destinationcountry,datedeparture=datedeparture,timedeparture=timedeparture,datereturn=datereturn,timereturn=timereturn,airport=airport,luggage=luggage,airlinename=airlinename,flightnumber=flightnumber,adults=adults,children=children,hotel=hotel,pickup=pickup,passportnumber=passportnumber,passportex=passportex,msg=msg)
    insertquery.save()
    print("success")
    return render(request,"submit.html",context)