import google.generativeai as genai
from odoo import models, fields, api, _
from odoo.exceptions import UserError

class BarAssetDepreciation(models.Model):
    _name = 'bar.asset.depreciation'
    _description = 'Khấu hao tài sản'

    asset_id = fields.Many2one('bar.asset', string='Tài sản', required=True)
    depreciation_date = fields.Date(string='Ngày khấu hao', default=fields.Date.context_today)
    depreciation_duration = fields.Integer(string='Số tháng khấu hao', default=60)
    
    purchase_value = fields.Float(related='asset_id.total_value', string='Tổng nguyên giá', store=True, readonly=True)
    employee_id = fields.Many2one('custom.hr.employee', related='asset_id.employee_id', string='Người phụ trách', store=True, readonly=True)
    
    monthly_depreciation = fields.Float(string='Giá trị khấu hao tháng', compute='_compute_monthly', store=True)
    ai_analysis = fields.Text(string="AI Phân tích & Đánh giá", readonly=True)

    @api.depends('purchase_value', 'depreciation_duration')
    def _compute_monthly(self):
        for record in self:
            if record.purchase_value and record.depreciation_duration > 0:
                record.monthly_depreciation = record.purchase_value / record.depreciation_duration
            else:
                record.monthly_depreciation = 0.0

    def action_ask_ai_advice(self):
        # Đảm bảo Key bắt đầu bằng AIzaSy...
        gemini_key = "AIzaSyBIJIvmcErGxqXIej99vo0d_CXsQepm4WA" 
        
        if not gemini_key:
            raise UserError("Vui lòng cấu hình API Key Gemini!")

        try:
            import google.generativeai as genai
            genai.configure(api_key=gemini_key)
            
            model = genai.GenerativeModel("gemini-2.5-flash")

            for record in self:
                # Prompt tối ưu để AI phản hồi đúng khung pháp lý Việt Nam
                prompt = f"""
                Phân tích khấu hao tài sản: {record.asset_id.display_name}
                Nguyên giá: {record.purchase_value:,.0f} VNĐ
                Thời gian: {record.depreciation_duration} tháng
                Dựa trên Thông tư 45/2013/TT-BTC, thời gian này có hợp lý không? 
                Trả lời ngắn gọn, xuống dòng rõ ràng.
                """
                
                response = model.generate_content(prompt)
                
                # Hiển thị trên widget HTML của Odoo
                if response.text:
                    record.ai_analysis = response.text.replace('\n', '<br/>')
                
        except Exception as e:
            # In lỗi chi tiết ra Terminal để bạn theo dõi
            print("DEBUG GEMINI ERROR: ", str(e))
            raise UserError("Lỗi Gemini AI: %s" % str(e))