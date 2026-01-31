from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_receipt_pdf(receipt, path):
    c = canvas.Canvas(path, pagesize=A4)
    y = 800

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, receipt["store"]["name"])
    y -= 30


    c.setFont("Helvetica", 10)
    c.drawString(50, y, f"Receipt: {receipt['receipt_number']}")
    y-= 20

    for item in receipt["items"]:
        c.drawString(
            50, y,
            f"{item['name']} x{item['quantity']} - {item['line_total']}"
        )
        y -= 15

    y -= 20
    c.drawString(50, y, f"TOTAL: {receipt['totals']['total']}")
    y -= 15
    c.drawString(50, y, f"CHANGE: {receipt['totals']['change']}")

    c.showPage()
    c.save()