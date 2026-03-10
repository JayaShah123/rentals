# Copyright (c) 2026, JS and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class RideBooking(Document):
	def validate(self):
		if not self.rate:
			self.rate = frappe.db.get_single_value("Rentals Settings", "standard_rate")
			frappe.throw("Please provide a rate")
		total=0
		for item in self.items:
			total+= item.distance_in_km
		
		self.amount=total*self.rate
		
