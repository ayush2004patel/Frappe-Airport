# # Copyright (c) 2025, Ayush Patel and contributors
# # For license information, please see license.txt

# # import frappe
# from frappe.model.document import Document


# class Airplane(Document):
# 	pass


# airplane.py

import frappe
from frappe.model.document import Document

class Airplane(Document):
    def autoname(self):
        if self.airline:
            # Count how many airplanes exist for this airline
            count = frappe.db.count("Airplane", {"airline": self.airline}) + 1
            # Format the count as 3-digit number (e.g., 001)
            self.name = f"{self.airline}-{str(count).zfill(3)}"
