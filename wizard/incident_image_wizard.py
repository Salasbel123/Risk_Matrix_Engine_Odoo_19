from odoo import models, fields, api

class IncidentImageWizard(models.TransientModel):
    _name = 'hse.incident.image.wizard'
    _description = 'Incident Images Wizard'

    incident_ids = fields.Many2many(
        comodel_name='hse.incident',
        string='Incidents',
        default=lambda self: self._default_incidents()
    )

    def _default_incidents(self):
        return self.env.context.get('active_ids')