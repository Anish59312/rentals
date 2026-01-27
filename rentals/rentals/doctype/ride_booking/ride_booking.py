# Copyright (c) 2026, ANISH and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class RideBooking(Document):
	def validate(self):

		if not self.rate:
			frappe.db

		total_distance=0
		for item in self.data:
			total_distance += item.distance

		self.total_amount = total_distance*self.rate

