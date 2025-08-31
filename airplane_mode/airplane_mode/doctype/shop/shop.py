# Copyright (c) 2025, Ayush Patel and contributors
# For license information, please see license.txt

# import frappe

import frappe
from frappe.model.document import Document

class Shop(Document):
    def autoname(self):
        self.name = self.shop_name.lower().replace(" ", "-")
