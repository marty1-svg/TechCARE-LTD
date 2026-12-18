{
    "name": "TechCARE Core",
    "summary": "Shared foundations for the TechCARE integrated business platform",
    "version": "20.0.1.0.0",
    "category": "Services/TechCARE",
    "license": "LGPL-3",
    "author": "TechCARE Ltd",
    "website": "https://techcareltd.wordpress.com/",
    "depends": ["base", "contacts", "mail"],
    "data": [
        "security/techcare_security.xml",
        "security/ir.model.access.csv",
        "views/techcare_client_views.xml",
    ],
    "application": True,
    "installable": True,
}
