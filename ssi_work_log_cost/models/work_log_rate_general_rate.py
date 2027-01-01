# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models
from odoo.osv import expression


class WorkLogRateGeneralRate(models.Model):
    """
    General rate line of a work log rate document.

    Each line defines the pricelist used for one product.
    """

    _name = "work_log_rate.general_rate"
    _description = "Work Log Rate - General"

    rate_id = fields.Many2one(
        string="# Rate",
        comodel_name="work_log_rate",
        required=True,
        ondelete="cascade",
    )
    product_id = fields.Many2one(
        string="Product",
        comodel_name="product.product",
        required=True,
        ondelete="restrict",
    )
    pricelist_id = fields.Many2one(
        string="Pricelist",
        comodel_name="product.pricelist",
        required=True,
        ondelete="restrict",
    )

    def name_get(self):
        """
        Build the display name from the rate document and the product.

        :return: List of ``(id, name)`` tuples.
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.rate_id.display_name,
                record.product_id.display_name,
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """
        Search by rate number, product name or pricelist name.

        Empty terms and negative operators fall back to the default
        search.

        :param str name: Text typed by the user.
        :param list args: Additional search domain.
        :param str operator: Comparison operator.
        :param int limit: Maximum number of records returned.
        :param int name_get_uid: User used to check access rights.
        :return: Ids of the matching records.
        """
        if not name or operator in expression.NEGATIVE_TERM_OPERATORS:
            return super()._name_search(
                name,
                args=args,
                operator=operator,
                limit=limit,
                name_get_uid=name_get_uid,
            )
        domain = [
            "|",
            "|",
            ("rate_id.name", operator, name),
            ("product_id.name", operator, name),
            ("pricelist_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )
