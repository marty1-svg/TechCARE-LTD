from odoo import fields, models


class TechcareRetailShop(models.Model):
    _name = "techcare.retail.shop"
    _description = "TechCARE Retail Shop"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "name"

    name = fields.Char(required=True, tracking=True)
    code = fields.Char(required=True, copy=False, tracking=True)
    company_id = fields.Many2one(
        "res.company", required=True, default=lambda self: self.env.company, index=True
    )
    partner_id = fields.Many2one("res.partner", string="Business Contact", ondelete="restrict")
    warehouse_id = fields.Many2one(
        "stock.warehouse",
        string="Warehouse",
        domain="[('company_id', '=', company_id)]",
        check_company=True,
    )
    pos_config_id = fields.Many2one(
        "pos.config",
        string="Point of Sale",
        domain="[('company_id', '=', company_id)]",
        check_company=True,
    )
    state = fields.Selection(
        [("setup", "Setup"), ("active", "Active"), ("paused", "Paused")],
        default="setup",
        required=True,
        tracking=True,
    )
    notes = fields.Text()

    _sql_constraints = [
        (
            "retail_shop_code_company_unique",
            "unique(company_id, code)",
            "Shop codes must be unique within a company.",
        )
    ]
