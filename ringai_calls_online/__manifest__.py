{
    "name": "RingAI Calls (Online)",
    "version": "19.0.1.0.0",
    "category": "Sales/CRM",
    "summary": "RingAI AI phone assistant calls in Odoo Online: summary, transcript and call-back activities per contact.",
    "author": "Woon IoT BV (RingAI)",
    "website": "https://ringai.nl/odoo",
    "license": "LGPL-3",
    "depends": ["base_automation", "mail", "contacts"],
    "data": [
        "data/model.xml",
        "security/ir.model.access.csv",
        "views/views.xml",
        "data/automation.xml",
    ],
    "images": ["static/description/banner.png"],
    "installable": True,
    "application": True,
}
