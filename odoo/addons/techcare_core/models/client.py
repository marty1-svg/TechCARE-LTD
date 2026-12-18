from odoo import api, fields, models


class TechcareClient(models.Model):
    _name = "techcare.client"
    _description = "TechCARE Client Organisation"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "name"

    name = fields.Char(required=True, tracking=True)
    partner_id = fields.Many2one(
        "res.partner",
        string="Primary Contact",
        required=True,
        tracking=True,
        ondelete="restrict",
    )
    company_id = fields.Many2one(
        "res.company",
        string="Odoo Company",
        required=True,
        default=lambda self: self.env.company,
        index=True,
    )
    service_type = fields.Selection(
        [
            ("school", "School"),
            ("sacco", "SACCO / Chama"),
            ("retail", "Retail / Shop"),
            ("other", "Other Business"),
        ],
        required=True,
        default="other",
        tracking=True,
    )
    status = fields.Selection(
        [
            ("lead", "Onboarding"),
            ("active", "Active"),
            ("suspended", "Suspended"),
            ("closed", "Closed"),
        ],
        required=True,
        default="lead",
        tracking=True,
    )
    phone = fields.Char(related="partner_id.phone", string="Phone", readonly=False)
    email = fields.Char(related="partner_id.email", string="Email", readonly=False)
    notes = fields.Text()
    onboarding_date = fields.Date(default=fields.Date.context_today)

    _sql_constraints = [
        (
            "techcare_client_company_partner_unique",
            "unique(company_id, partner_id)",
            "This contact is already registered as a TechCARE client for this company.",
        )
    ]

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vals.setdefault("company_id", self.env.company.id)
        return super().create(vals_list)
