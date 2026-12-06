from fastapi import FastAPI
from crud import read_parking_spaces,read_parking_by_id,create_parking,update_parking,delete_parking,search_parking_by_location,filter_parking,create_booking,read_customer_bookings,cancel_booking,read_provider_bookings,update_booking_status

from fastapi.templating import Jinja2Templates
from fastapi import Request,Form
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from datetime import date, datetime



from pydantic import BaseModel

class ParkingCreate(BaseModel):
    provider_id: int
    location: str
    vehicle_type: str
    price: float
    description: str

class parkingupdate(BaseModel):
    location: str
    vehicle_type: str
    price: float
    description: str

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# =====================================html connecting routers==========================================

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )
@app.get("/parking-page")
def parking_page(request: Request):
    parking_spaces = read_parking_spaces()

    return templates.TemplateResponse(
        request=request,
        name="parking.html",
        context={"parking_spaces": parking_spaces}
    )

@app.get("/search-parking")
def search_parking(request: Request, location: str = ""):

    if location:
        parking_spaces = search_parking_by_location(location)
    else:
        parking_spaces = read_parking_spaces()

    return templates.TemplateResponse(
        request=request,
        name="parking.html",
        context={"parking_spaces": parking_spaces}
    )

@app.get("/provider")
def provider_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="provider.html",
        context={}
    )
@app.post("/provider")
def submit_parking(
    provider_id: int = Form(...),
    location: str = Form(...),
    vehicle_type: str = Form(...),
    price: float = Form(...),
    description: str = Form(...)
):
    create_parking(
        provider_id,
        location,
        vehicle_type,
        price,
        description
    )

    return RedirectResponse(
        url="/parking-page",
        status_code=303
    )

# ===========================================================================================================================

@app.get("/parking")
def get_parking():
    return read_parking_spaces()

@app.get("/parking/{parking_id}")
def get_parking_by_id(parking_id: int):
    parking = read_parking_by_id(parking_id)

    if parking is None:
        return{"message":"Parking space not found"}
    return parking


@app.get("/booking/{parking_id}")
def booking_page(request: Request, parking_id: int):
    parking = read_parking_by_id(parking_id)

    if parking is None:
        return {"message": "Parking space not found"}

    return templates.TemplateResponse(
        request=request,
        name="booking.html",
        context={"parking": parking}
    )



@app.get("/parking-details/{parking_id}")
def parking_details(request: Request, parking_id: int):

    parking = read_parking_by_id(parking_id)

    if parking is None:
        return {"message": "Parking space not found"}

    return templates.TemplateResponse(
        request=request,
        name="parking_detail.html",
        context={"parking": parking}
    )


@app.post("/parking")
def add_parking(Parking: ParkingCreate):
    create_parking(
        Parking.provider_id,
        Parking.location,
        Parking.vehicle_type,
        Parking.price,
        Parking.description
    )

    return{
        "message":"Parking space added successfully!"
    }
@app.put("/parking/{parking_id}")
def edit_parking(parking_id: int, parking:parkingupdate):

    existing_parking = read_parking_by_id(parking_id)

    if existing_parking is None:
        return {"message":"Parking space not found"}

    update_parking(
        parking_id,
        parking.location,
        parking.vehicle_type,
        parking.price,
        parking.description
    )

    return{"message":"Parking space updated successfully!"}

@app.delete("/parking/{parking_id}")
def remove_parking(parking_id: int):

    existing_parking  = read_parking_by_id(parking_id)

    if existing_parking is None:
        return {"message":"Parking space not found"}

    delete_parking(parking_id)

    
    return{"message":"Parking space deleted successfully!"}



from datetime import date, datetime


@app.post("/booking")
def submit_booking(
    request: Request,
    parking_id: int = Form(...),
    booking_date: str = Form(...),
    start_time: str = Form(...),
    end_time: str = Form(...)
):
    try:
        selected_date = date.fromisoformat(booking_date)

        start = datetime.strptime(start_time, "%I:%M %p")
        end = datetime.strptime(end_time, "%I:%M %p")

        start_time_24 = start.strftime("%H:%M")
        end_time_24 = end.strftime("%H:%M")

    except ValueError:
        return {"message": "Invalid date or time format"}

    if selected_date < date.today():
        return {"message": "Past dates are not allowed"}

    if end <= start:
        return {"message": "End time must be after start time"}

    parking = read_parking_by_id(parking_id)

    if parking is None:
        return {"message": "Parking space not found"}

    customer_id = 7

    duration_hours = (end - start).total_seconds() / 3600

    amount = round(parking["price"] * duration_hours, 2)

    booking_id = create_booking(
        customer_id,
        parking_id,
        booking_date,
        start_time_24,
        end_time_24,
        amount
    )

    if booking_id is None:
       if booking_id is None:
        return templates.TemplateResponse(
            request=request,
            name="booking.html",
            context={
                "parking": parking,
                "message": "Sorry! This parking space is already booked for the selected time.",
                "message_type": "error"
            }
        )

    return templates.TemplateResponse(
        request=request,
        name="booking.html",
        context={
            "parking": parking,
            "message": "Your booking request has been submitted successfully!",
            "message_type": "success",
            "booking_id": booking_id,
            "booking_date": booking_date,
            "start_time": start.strftime("%I:%M %p"),
            "end_time": end.strftime("%I:%M %p"),
            "amount": amount,
            "status": "Pending"
        }
    )

@app.get("/my-bookings")
def my_bookings(request: Request, message: str = None):

    customer_id = 7

    bookings = read_customer_bookings(customer_id)
    for booking in bookings:
        start = datetime.strptime(booking["start_time"], "%H:%M")
        end = datetime.strptime(booking["end_time"], "%H:%M")

        booking["start_time_display"] = start.strftime("%I:%M %p")
        booking["end_time_display"] = end.strftime("%I:%M %p")

        duration_minutes = int((end - start).total_seconds() / 60)

        hours = duration_minutes // 60
        minutes = duration_minutes % 60

        booking["duration"] = f"{hours} hours {minutes} minutes"

    return templates.TemplateResponse(
        request=request,
        name="my_booking.html",
        context={
            "bookings": bookings,
            "message": message
        }
    )

@app.post("/cancel-booking/{booking_id}")
def cancel_customer_booking(booking_id: int):

    customer_id = 7

    result = cancel_booking(booking_id, customer_id)

    if result == 0:
        return RedirectResponse(
            url="/my-bookings?message=Booking%20cannot%20be%20cancelled",
            status_code=303
        )

    return RedirectResponse(
        url="/my-bookings?message=Booking%20cancelled%20successfully",
        status_code=303
    )



@app.get("/provider-dashboard")
def provider_dashboard(request: Request, provider_id: int = 2):

    bookings = read_provider_bookings(provider_id)

    return templates.TemplateResponse(
        request=request,
        name="provider_dashboard.html",
        context={
            "bookings": bookings,
            "provider_id": provider_id
        }
    )



@app.post("/accept-booking/{booking_id}")
def accept_booking(booking_id: int, provider_id: int = 2):

    result = update_booking_status(
        booking_id,
        provider_id,
        "Accepted"
    )

    if result == 0:
        return RedirectResponse(
            url=f"/provider-dashboard?provider_id={provider_id}&message=Booking%20cannot%20be%20accepted",
            status_code=303
        )

    return RedirectResponse(
        url=f"/provider-dashboard?provider_id={provider_id}#booking-{booking_id}",
        status_code=303
    )




@app.post("/reject-booking/{booking_id}")
def reject_booking(booking_id: int, provider_id: int = 2):

    result = update_booking_status(
        booking_id,
        provider_id,
        "Rejected"
    )

    if result == 0:
        return RedirectResponse(
            url=f"/provider-dashboard?provider_id={provider_id}&message=Booking%20cannot%20be%20rejected",
            status_code=303
        )

    return RedirectResponse(
        url=f"/provider-dashboard?provider_id={provider_id}#booking-{booking_id}",
        status_code=303
    )

