from odoo import fields, models


class TechcareSaccoMember(models.Model):
    _name = "techcare.sacco.member"
    _description = "SACCO / Chama Member"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "member_number"

    name = fields.Char(required=True, tracking=True)
    member_number = fields.Char(required=True, copy=False, tracking=True)
    partner_id = fields.Many2one("res.partner", string="Member Contact", required=True, ondelete="restrict")
    company_id = fields.Many2one(
        "res.company", required=True, default=lambda self: self.env.company, index=True
    )
    join_date = fields.Date(default=fields.Date.context_today)
    national_id_last4 = fields.Char(string="ID last 4 digits", size=4, groups="techcare_core.group_techcare_manager")
    state = fields.Selection(
        [("pending", "Pending"), ("active", "Active"), ("suspended", "Suspended"), ("exited", "Exited")],
        default="pending",
        required=True,
        tracking=True,
    )
    notes = fields.Text()

    _sql_constraints = [
        (
            "sacco_member_number_company_unique",
            "unique(company_id, member_number)",
            "Member numbers must be unique within an organisation.",
        )
    ]
