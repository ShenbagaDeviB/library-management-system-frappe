# Copyright (c) 2026, Shen and contributors
# For license information, please see license.txt

# import frappe
from frappe import _


def execute(filters: dict | None = None):
	"""Return columns and data for the report.

	This is the main entry point for the report. It accepts the filters as a
	dictionary and should return columns and data. It is called by the framework
	every time the report is refreshed or a filter is updated.
	"""
	columns = get_columns()
	data = get_data()

	return columns, data


def get_columns() -> list[dict]:
	return [
		{
			"label": _("Book Title"),
			"fieldname": "book_title",
			"fieldtype": "Data",
		},
		{
			"label": _("Author"),
			"fieldname": "author",
			"fieldtype": "Data",
		},
		{
			"label": _("Category"),
			"fieldname": "category",
			"fieldtype": "Data",
		},
		{
		"label": _("Price"),
		"fieldname": "price",
		"fieldtype": "Currency",
		},
	]


def get_data() -> list[list]:
	return [
		["1984", "George Orwell", "Dystopian", 450],
		["Malgudi Days", "R. K. Narayan", "Fiction", 350],
		["Wings of Fire", "A. P. J. Abdul Kalam", "Autobiography", 400],
		["Pride and Prejudice", "Jane Austen", "Romance", 300],
	]