{
    "name": "TechCARE School Management",
    "summary": "Learner and guardian foundations for Kenyan schools",
    "version": "20.0.1.0.0",
    "category": "Services/TechCARE",
    "license": "LGPL-3",
    "author": "TechCARE Ltd",
    "depends": ["base", "mail", "techcare_core"],
    "data": [
        "security/ir.model.access.csv",
        "security/techcare_school_rules.xml",
        "views/student_views.xml",
    ],
    "application": True,
    "installable": True,
}
