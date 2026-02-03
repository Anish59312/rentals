# Copyright (c) 2026, ANISH and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters: dict | None = None):
	"""Return columns and data for the report.

	This is the main entry point for the report. It accepts the filters as a
	dictionary and should return columns and data. It is called by the framework
	every time the report is refreshed or a filter is updated.
	"""

	# frappe.errprint(filters) # You may use this filter to process results further
	# frappe.errprint(type(filters))
	# frappe.errprint(id=frappe.get_doc(filters.values))
	# frappe.errprint(frappe.get_doc(*filters))
	# my_filter = {"doctype":1}
	# frappe.errprint(filters | my_filter)
	# pass this to get_data() and use it

	columns = get_columns()
	data = get_data()

	chart = {
		"data": {"labels": [d.make for d in data], "datasets": [{"values": [d.revenue for d in data]}]},
		"type": "donut",
	}

	return (
		columns,
		data,
		"Report of Revenu by Make",
		chart
	)



def get_columns() -> list[dict]:
	"""Return columns for the report.

	One field definition per column, just like a DocType field definition.
	"""
	return [
		{
			"label": _("Order Count"),
			"fieldname": "order_count",
			"fieldtype": "Data",
		},
		{
			"label": _("Revenue"),
			"fieldname": "revenue",
			"fieldtype": "Currency",
			"options": "INR",
		},
		{
			"label": _("Make"),
			"fieldname": "make",
			"fieldtype": "Data",
		},
	]


def get_data() -> list[list]:
	"""Return data for the report.

	The report data is a list of rows, with each row being a list of cell values.
	"""

	data = frappe.get_all(
		"Ride Booking",
		fields=[
			{"COUNT": "*", "AS": "order_count"},
			{"SUM": "total_amount", "AS": "revenue"},
			"vehicle.make",
		],
		filters=[{"docstatus": 1}],
		group_by="vehicle.make",
	)

	return data
