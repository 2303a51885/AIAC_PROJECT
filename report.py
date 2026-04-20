
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def generate_report(logs):
    file_path = "reports/cyber_report.pdf"
    c = canvas.Canvas(file_path, pagesize=letter)

    c.drawString(100, 750, "Self-Healing Cyber Defense Report")
    y = 700

    for log in logs:
        text = f"IP: {log['ip']} | Fail: {log['fail']}"
        c.drawString(100, y, text)
        y -= 20

    c.save()
    return file_path
