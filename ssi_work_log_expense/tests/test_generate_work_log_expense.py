# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestGenerateWorkLogExpense(YamlTransactionCase):
    """Cover the access rights of ``generate_work_log_expense``."""

    def test_generate_work_log_expense(self):
        """Run the wizard access right scenarios."""
        self.run_yaml_scenario("test_data_generate_work_log_expense.yaml")
