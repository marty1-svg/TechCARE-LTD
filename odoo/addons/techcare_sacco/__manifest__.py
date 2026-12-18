{
    "name": "TechCARE SACCO and Chama",
    "summary": "Member registry foundations for SACCOs and Chamas",
    "version": "20.0.1.0.0",
    "category": "Services/TechCARE",
    "license": "LGPL-3",
    "author": "TechCARE Ltd",
    "depends": ["base", "mail", "techcare_core"],
    "data": [
        "security/ir.model.access.csv",
        "security/techcare_sacco_rules.xml",
        "views/member_views.xml",
    ],
    "application": True,
    "installable": True,
}
