# # Copyright (c) 2025, Ayush Patel and contributors
# # For license information, please see license.txt

# # import frappe
# from frappe.model.document import Document


# class AirplaneTicket(Document):
# 	pass



# import frappe
# from frappe.model.document import Document

# class AirplaneTicket(Document):
#     def validate(self):
#         if self.arrival_time and self.departure_time and self.arrival_time <= self.departure_time:
#             frappe.throw("Arrival time must be after departure time.")


# import frappe
# from frappe.model.document import Document

# class AirplaneTicket(Document):

#     def autoname(self):
#         # Default airline code
#         airline_code = "AIR"

#         # Use airplane_flight field correctly
#         if self.airplane_flight:
#             flight_doc = frappe.get_doc("Airplane Flight", self.airplane_flight)
#             if flight_doc.airline:
#                 airline_doc = frappe.get_doc("Airline", flight_doc.airline)
#                 airline_code = airline_doc.name[:3].upper()

#         # Generate a short flight code from airplane_flight
#         flight_code = self.airplane_flight[:6].upper() if self.airplane_flight else "FLIGHT"

#         # Count existing tickets for the same flight
#         existing_count = frappe.db.count("Airplane Ticket", {"airplane_flight": self.airplane_flight}) + 1

#         # Set a meaningful name
#         self.name = f"TKT-{airline_code}-{flight_code}-{str(existing_count).zfill(4)}"


#     def validate(self):
#         self.total_seats = len(self.airplane_seats or [])

#         if self.arrival_time and self.departure_time and self.arrival_time <= self.departure_time:
#             frappe.throw("Arrival time must be after departure time.")

#         # Prevent duplicate seats
#         seat_numbers = [seat.seat_number for seat in self.airplane_seats]
#         if len(seat_numbers) != len(set(seat_numbers)):
#             frappe.throw("Duplicate seats are not allowed.")


# def on_submit(self):
#     passenger = frappe.get_doc("Flight Passenger", self.passenger)
#     email = passenger.email

#     message = f"""
#     Dear {passenger.first_name},

#     Your airplane ticket has been successfully booked.
#     Details:
#     - Flight: {self.airplane_flight}
#     - Gate: {self.gate_number}
#     - Seat: {self.seat_number}

#     Thank you for choosing us.
#     """

#     frappe.enqueue(
#         method=frappe.sendmail,
#         queue='short',
#         recipients=["doc.email"],
#         subject="Your Airplane Ticket is Confirmed",
#         message=message
#     )

#     frappe.msgprint("Ticket booked. Email should be queued now.")

    







# Copyright (c) 2025, Ayush Patel and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class AirplaneTicket(Document):

    def autoname(self):
        # Default airline code
        airline_code = "AIR"

        # Use airplane_flight field correctly
        if self.airplane_flight:
            flight_doc = frappe.get_doc("Airplane Flight", self.airplane_flight)
            if flight_doc.airline:
                # Ensure 'Airline' DocType exists and has a 'name'
                # Assuming flight_doc.airline itself is the name/ID of the airline
                airline_code = flight_doc.airline[:3].upper() # Use flight_doc.airline directly if it's the name/ID
                # If flight_doc.airline links to an 'Airline' DocType, use this:
                # airline_doc = frappe.get_doc("Airline", flight_doc.airline)
                # airline_code = airline_doc.name[:3].upper()

        # Generate a short flight code from airplane_flight
        # Using airplane_flight as the name/ID of the flight document
        flight_code = self.airplane_flight[:6].upper() if self.airplane_flight else "FLIGHT"

        # Count existing tickets for the same flight
        existing_count = frappe.db.count("Airplane Ticket", {"airplane_flight": self.airplane_flight}) + 1

        # Set a meaningful name
        self.name = f"TKT-{airline_code}-{flight_code}-{str(existing_count).zfill(4)}"

    def validate(self):
        # Removed the `airplane_seats` related validation as it's no longer a table field
        # The `total_seats` and `duplicate seats` check were for the table.
        # Now, `seat_number` is a single field.

        if self.arrival_time and self.departure_time and self.arrival_time <= self.departure_time:
            frappe.throw("Arrival time must be after departure time.")

    def on_submit(self):
        # Fetch passenger details for email
        # Assuming 'passenger' field links to a 'Flight Passenger' DocType
        # and 'Flight Passenger' has 'first_name' and 'email' fields.
        passenger_doc = frappe.get_doc("Flight Passenger", self.passenger)
        
        # Using self.email directly for recipient as per previous discussions
        recipient_email = self.email if self.email else passenger_doc.email

        message = f"""
        <p>Dear {passenger_doc.first_name if passenger_doc else 'Passenger'},</p>

        <p>Your airplane ticket has been successfully booked!</p>
        <p>Here are your flight details:</p>
        <ul>
            <li><b>Ticket ID:</b> {self.name}</li>
            <li><b>Flight:</b> {self.airplane_flight}</li>
            <li><b>Gate:</b> {self.gate_number or 'N/A'}</li>
            <li><b>Seat:</b> {self.seat_number or 'N/A'}</li>
        </ul>
        <p>Thank you for choosing us.</p>
        <p>Best regards,<br>Your Airline Team</p>
        """
        
        if recipient_email:
            frappe.enqueue(
                method=frappe.sendmail,
                queue='short',
                recipients=recipient_email, # Corrected: use the variable directly
                subject="Your Airplane Ticket is Confirmed",
                message=message
            )
            frappe.msgprint("Ticket booked. Email should be queued now.")
        else:
            frappe.msgprint("Ticket booked. No email sent: Recipient email not found.")