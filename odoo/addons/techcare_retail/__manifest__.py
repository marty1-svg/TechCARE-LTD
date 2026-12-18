{
    "name": "TechCARE Retail Operations",
    "summary": "Retail shop register and configuration for Odoo POS and Inventory",
    "version": "20.0.1.0.0",
    "category": "Services/TechCARE",
    "license": "LGPL-3",
    "author": "TechCARE Ltd",
    "depends": ["base", "stock", "point_of_sale", "account", "techcare_core"],
    "data": [
        "security/ir.model.access.csv",
        "security/techcare_retail_rules.xml",
        "views/shop_views.xml",
    ],
    "application": True,
    "installable": True,
}
