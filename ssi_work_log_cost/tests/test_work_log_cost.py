# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestWorkLogCost(YamlTransactionCase):
    """Test the work log rate document and its general rates."""

    def test_work_log_cost(self):
        """Run the YAML scenarios of the module."""
        self.run_yaml_scenario("test_data_work_log_cost.yaml")

    def test_general_rate_name_search(self):
        """
        Search general rates by product name through ``name_search``.

        Pure Python -- trigger P1 (L-01: the ``call`` action discards the
        method return value, so the search result cannot be asserted).
        """
        employee = self.env["hr.employee"].create({"name": "Test Employee Name Search"})
        product = self.env["product.product"].create(
            {"name": "Test Product Name Search"}
        )
        pricelist = self.env["product.pricelist"].create(
            {"name": "Test Pricelist Name Search"}
        )
        rate = self.env["work_log_rate"].create(
            {
                "employee_id": employee.id,
                "date": "2024-01-01",
                "date_start": "2024-01-01",
            }
        )
        general_rate = self.env["work_log_rate.general_rate"].create(
            {
                "rate_id": rate.id,
                "product_id": product.id,
                "pricelist_id": pricelist.id,
            }
        )
        model = self.env["work_log_rate.general_rate"]

        found = model.name_search("Test Product Name Search")
        self.assertEqual([item[0] for item in found], general_rate.ids)

        not_found = model.name_search("zzqx-no-such-rate")
        self.assertFalse(not_found)

        ids = [item[0] for item in model.name_search("")]
        self.assertIn(general_rate.id, ids)

        excluded = model.name_search("Test Product Name Search", operator="not ilike")
        self.assertNotIn(general_rate.id, [item[0] for item in excluded])
