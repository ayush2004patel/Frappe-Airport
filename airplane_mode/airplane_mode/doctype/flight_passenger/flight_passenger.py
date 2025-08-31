# # Copyright (c) 2025, Ayush Patel and contributors
# # For license information, please see license.txt

# # import frappe
# from frappe.model.document import Document


# class FlightPassenger(Document):
# 	pass


import frappe
from frappe.model.document import Document

class FlightPassenger(Document):
    def validate(self):
        name_parts = [self.first_name, self.middle_name, self.last_name]
        self.full_name = " ".join(filter(None, name_parts))
