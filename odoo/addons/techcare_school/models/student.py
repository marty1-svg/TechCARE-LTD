from odoo import fields, models


class TechcareSchoolStudent(models.Model):
    _name = "techcare.school.student"
    _description = "School Learner"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "name"

    name = fields.Char(required=True, tracking=True)
    admission_number = fields.Char(required=True, copy=False, tracking=True)
    partner_id = fields.Many2one("res.partner", string="Learner Contact", ondelete="restrict")
    guardian_id = fields.Many2one("res.partner", string="Parent / Guardian", ondelete="restrict")
    company_id = fields.Many2one(
        "res.company", required=True, default=lambda self: self.env.company, index=True
    )
    date_of_birth = fields.Date()
    gender = fields.Selection(
        [("female", "Female"), ("male", "Male"), ("other", "Other")],
        tracking=True,
    )
    class_name = fields.Char(string="Class / Grade", tracking=True)
    admission_date = fields.Date(default=fields.Date.context_today)
    state = fields.Selection(
        [("applicant", "Applicant"), ("active", "Active"), ("inactive", "Inactive"), ("graduated", "Graduated")],
        default="applicant",
        required=True,
        tracking=True,
    )
    notes = fields.Text()

    _sql_constraints = [
        (
            "school_student_admission_company_unique",
            "unique(company_id, admission_number)",
            "Admission numbers must be unique within a school company.",
        )
    ]
