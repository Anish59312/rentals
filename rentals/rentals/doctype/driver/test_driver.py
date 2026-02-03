# Copyright (c) 2026, ANISH and Contributors
# See license.txt

import frappe
from frappe.tests import IntegrationTestCase


# On IntegrationTestCase, the doctype test records and all
# link-field test record dependencies are recursively loaded
# Use these module variables to add/remove to/from that list
EXTRA_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]
IGNORE_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]



class IntegrationTestDriver(IntegrationTestCase):
	"""
	Integration tests for Driver.
	Use this class for testing interactions between multiple components.
	"""

	pass

	def test_full_name_correctly_set(self):
		test_driver = frappe.new_doc('Driver')
		test_driver.first_name = "ANISH1"
		test_driver.second_name = "THAKKAR1"
		test_driver.license_number = 'TEST'
		test_driver.save()

		self.assertEqual(test_driver.full_name, 'ANISH1 THAKKAR1')

	def test_full_name_correctly_set_when_lastname_not_set(self):
		test_driver = frappe.new_doc('Driver')
		test_driver.first_name = "ANISH1"
		test_driver.second_name = "THAKKAR1"
		test_driver.license_number = 'TEST'
		test_driver.save()

		self.assertEqual(test_driver.full_name, 'ANISH1 THAKKAR1')
