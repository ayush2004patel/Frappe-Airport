# Copyright (c) 2025, Ayush Patel and contributors
# For license information, please see license.txt

# import frappe

import frappe
from frappe.model.document import Document

class Tenant(Document):
    def autoname(self):
        self.name = self.tenant_name.lower().replace(" ", "-")