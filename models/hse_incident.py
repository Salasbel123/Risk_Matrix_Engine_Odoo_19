from odoo import models, fields, api
from datetime import timedelta

class HSEIncident(models.Model):
    _name = 'hse.incident'
    _description = 'HSE Incident Tracker'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    name = fields.Char(string='Reference', required=True, copy=False, readonly=True, default='New')
    description = fields.Text(string='Description', required=True)
    image = fields.Image(string="Incident Image", max_width=1024, max_height=1024)
    location_id = fields.Many2one('res.partner', string="Incident Location", tracking=True)
    probability = fields.Selection([
        ('1', '1 - Rare (نادر)'),
        ('2', '2 - Unlikely (غير محتمل)'),
        ('3', '3 - Possible (ممكن)'),
        ('4', '4 - Likely (محتمل)'),
        ('5', '5 - Almost Certain (شبه مؤكد)')
    ], string='Probability', required=True, default='1')

    severity = fields.Selection([
        ('1', '1 - Negligible (طفيف)'),
        ('2', '2 - Minor (بسيط)'),
        ('3', '3 - Moderate (متوسط)'),
        ('4', '4 - Major (كبير)'),
        ('5', '5 - Catastrophic (كارثي)')
    ], string='Severity', required=True, default='1')

    risk_score = fields.Integer(string='Risk Score', compute='_compute_risk_level', store=True)
    risk_level = fields.Selection([
        ('low', 'Low (منخفض)'),
        ('medium', 'Medium (متوسط)'),
        ('high', 'High (عالي)'),
        ('extreme', 'Extreme (شديد الخطورة)')
    ], string='Risk Level', compute='_compute_risk_level', store=True)
    
    color = fields.Integer(string='Color Index', compute='_compute_risk_level', store=True)

    state = fields.Selection([
        ('draft', 'Draft (مسودة)'),
        ('investigating', 'Under Investigation (قيد التحقيق)'),
        ('resolved', 'Resolved (تمت المعالجة)'),
        ('closed', 'Closed (مغلق)')
    ], string='Status', default='draft', tracking=True)

    def action_investigate(self):
        for record in self:
            record.state = 'investigating'

    def action_resolve(self):
        for record in self:
            record.state = 'resolved'

    def action_close(self):
        for record in self:
            record.state = 'closed'

    def action_draft(self):
        for record in self:
            record.state = 'draft'

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('hse.incident') or 'New'
        return super().create(vals_list)

    @api.depends('probability', 'severity')
    def _compute_risk_level(self):
        for record in self:
            score = 1
            level = 'low'
            color = 10 

            if record.probability and record.severity:
                score = int(record.probability) * int(record.severity)

                if score <= 4:
                    level = 'low'
                    color = 10 
                elif score <= 12:
                    level = 'medium'
                    color = 3  
                elif score <= 16:
                    level = 'high'
                    color = 2  
                else:
                    level = 'extreme'
                    color = 1  

            record.risk_score = score
            record.risk_level = level
            record.color = color

    is_escalated = fields.Boolean(
        string="Escalated", 
        default=False, 
        readonly=True, 
        tracking=True
    )

    @api.model
    def _cron_auto_escalate_incidents(self):
        time_threshold = fields.Datetime.now() - timedelta(minutes=1)
        
        overdue_incidents = self.search([
            ('state', 'in', ['draft', 'investigating']),
            ('create_date', '<', time_threshold),
            ('is_escalated', '=', False)
        ])
        
        for incident in overdue_incidents:
            incident.is_escalated = True
            incident.message_post(
                body="⚠️ <b>Auto Escalation:</b> This incident has exceeded the 24-hour time limit without resolution or closure.",
                message_type="notification",
                subtype_xmlid="mail.mt_note"
            )