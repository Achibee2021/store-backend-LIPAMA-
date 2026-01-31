from app.database.connection import connect_to_DB

def build_receipt(sale_id):
    db = connect_to_DB()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
            SELECT s.*, u.username as cashier_name
            FROM sales s
            JOIN users u ON u.id = s.user_id
            WHERE s.id = %s
        """, (sale_id,))
    
    sale = cursor.fetchone()

    cursor.execute("""
            SELECT si.quantity, si.unit_price, si.line_total,
                    p.name AS product_name, si.product_id
            FROM sales_items si
            JOIN products p ON p.id = si.product_id
            WHERE si.sale_id = %s
        """, (sale_id,))
    
    sale["sales_items"] = cursor.fetchall()


    cursor.close()
    db.close()

    return sale