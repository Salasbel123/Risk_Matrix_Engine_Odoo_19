from odoo import http
from odoo.http import request

class HSEPublicController(http.Controller):

    @http.route('/hse/report', type='http', auth='public', website=False)
    def hse_report_form(self, **kw):
        return """
            <!DOCTYPE html>
            <html lang="ar" dir="rtl">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>الإبلاغ السريع عن حادث - HSE</title>
                <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
            </head>
            <body class="bg-light">
                <div class="container mt-5">
                    <div class="card shadow p-4" style="max-width: 600px; margin: auto;">
                        <h3 class="text-center mb-4 text-danger">⚠️ نظام الإبلاغ السريع عن المخاطر</h3>
                        <form action="/hse/report/submit" method="POST">
                            <div class="mb-3">
                                <label for="description" class="form-label font-weight-bold">صف الخطر أو الحادث باختصار:</label>
                                <textarea class="form-control" id="description" name="description" rows="4" required placeholder="مثال: تسرب مياه بجانب اللوحة الكهربائية..."></textarea>
                            </div>
                            <div class="mb-3">
                                <label for="severity" class="form-label">درجة الشدة المتوقعة:</label>
                                <select class="form-select" id="severity" name="severity">
                                    <option value="1">1 - طفيف (Negligible)</option>
                                    <option value="2">2 - بسيط (Minor)</option>
                                    <option value="3">3 - متوسط (Moderate)</option>
                                    <option value="4">4 - كبير (Major)</option>
                                    <option value="5" selected>5 - كارثي (Catastrophic)</option>
                                </select>
                            </div>
                            <div class="mb-3">
                                <label for="probability" class="form-label">احتمالية وقوع الخطر:</label>
                                <select class="form-select" id="probability" name="probability">
                                    <option value="1">1 - نادر (Rare)</option>
                                    <option value="2">2 - مستبعد (Unlikely)</option>
                                    <option value="3">3 - محتمل (Possible)</option>
                                    <option value="4">4 - مرجح (Likely)</option>
                                    <option value="5">5 - متكرر (Frequent)</option>
                                </select>
                            </div>
                            <button type="submit" class="btn btn-danger w-100 py-2">إرسال البلاغ فوراً</button>
                        </form>
                    </div>
                </div>
            </body>
            </html>
        """

    @http.route('/hse/report/submit', type='http', auth='public', methods=['POST'], csrf=False, website=False)
    def hse_report_submit(self, **post):
        description = post.get('description')
        severity = post.get('severity', '1')
        probability = post.get('probability', '1')
        
        if description:
            request.env['hse.incident'].sudo().create({
                'description': description,
                'severity': severity,
                'probability': probability,
            })
            return """
                <!DOCTYPE html>
                <html lang="ar" dir="rtl">
                <head><meta charset="UTF-8"><link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet"></head>
                <body class="bg-light text-center py-5">
                    <div class="container mt-5">
                        <div class="card shadow p-5" style="max-width: 600px; margin: auto;">
                            <h2 class="text-success">✅ تم إرسال البلاغ بنجاح!</h2>
                            <p class="lead mt-3">شكراً لتعاونك. تم تسجيل البلاغ في نظام السلامة ومتابعته من قبل الإدارة.</p>
                            <a href="/hse/report" class="btn btn-primary mt-3">إبلاغ عن حالة أخرى</a>
                        </div>
                    </div>
                </body>
                </html>
            """
        return "Error: Description is required."