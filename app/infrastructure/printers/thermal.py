from escpos.printer import Usb

def print_thermal_receipt(receipt):
    p = Usb(0x04b8, 0x0e15)

    p.set(align='center', bold=True)
    p.text(receipt["store"]["name"] + "\n")
    p.set(align='left', bold=False)

    p.text(f"Receipt: {receipt['receipt_number']} \n")
    p.text(f"Date: {receipt['sale']['date']}\n\n")

    for item in receipt["items"]:
        p.text(f"{item['name']} x{item['quantity']} {item['line_total']}\n")
    
    p.text("\n")
    p.text(f"TOTAL: {receipt['totals']['total']}\n")
    p.text(f"CASH: {receipt['totals']['amount_received']}\n")
    p.text(f"CHANGE: {receipt['totals']['change']}\n")


    p.text("\n" + receipt["footer"] + "\n")
    p.cut()