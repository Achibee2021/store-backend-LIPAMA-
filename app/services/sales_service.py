from app.database.connection import connect_to_DB
from fastapi import HTTPException
from app.shemas.sales_shemas import SalesCreate
from app.services.receipt_service import build_receipt
import json
from datetime import datetime, timezone

def get_all_sales_service():
    result = [] # list to store database response
    db = connect_to_DB() # etablish connection to the database

    # SQL query to retrieve all the values in the database

    query = """ SELECT * FROM sales"""
    # statement of excution and store response as a dictionnary
    with db.cursor() as cursor:
        cursor.execute(query)
        col_names = [i[0] for i in cursor.description]
        row_tuples = cursor.fetchall()
        if row_tuples:
            for row in row_tuples:
                rw = dict(zip(col_names, row))
                result.append(rw)
        else:
             raise HTTPException(status_code=404, detail='Empty Table')
    db.close()
    return result

def get_sales_by_id_service(id):
    db = connect_to_DB()
    try:
        query = """ SELECT
                    s.id,
                    s.sale_date,
                    s.total_amount,
                    s.payment_method,
                    s.amount_received,
                    s.change_amount,
                    s.status,
                    s.user_id,
                    s.customer_id,
                    JSON_ARRAYAGG(
                        JSON_OBJECT(
                            'product_id', si.product_id,
                            'product_name', p.name,
                            'unit_price', si.unit_price,
                            'quantity', si.quantity,
                            'line_total', si.line_total
                        )
                    ) AS sales_items
                    FROM sales s
                    JOIN sales_items si ON si.sale_id = s.id
                    JOIN products p ON p.id = si.product_id
                    WHERE s.id = %s 
                    GROUP BY s.id
                    """
        with db.cursor(dictionary=True) as cursor:
            cursor.execute(query, (id,))
            sale = cursor.fetchone()
            if  not sale:
                raise HTTPException(status_code=404, detail='Sale not found')
            sale['sales_items'] = json.loads(sale['sales_items'])
            return sale
               
    except HTTPException:
        raise
    except Exception as e:
        print(f"an Error occured : {e}")
        raise HTTPException(status_code=500, detail="Internal server Error")
    finally:
        db.close() 
    

def create_sales_service(sales_data: SalesCreate, cashier_id: int):
    db = connect_to_DB()
 
    try:
        with db.cursor(dictionary=True) as cursor:
            #db.begin()
            add_fields = sales_data.model_dump(exclude={"sales_items"})
            add_fields["user_id"] = cashier_id
            sales_items = sales_data.sales_items

            # Validate stock
            for item in sales_items:
                cursor.execute(
                    "SELECT stock_quantity FROM products WHERE id = %s FOR UPDATE",
                    (item.product_id,)
                )

                product = cursor.fetchone()

                if not product or product["stock_quantity"] < item.quantity:
                    raise HTTPException (
                        status_code=400, 
                        detail=f"Indufficient stock for product {item.product_id}"
                    )
             # join the clauses to facilitate the querry
            join_parameters = ', '.join(add_fields.keys())
            join_encode = ', '.join(["%s"] * len(add_fields))
            values = tuple(add_fields.values())

            query = f"""INSERT INTO sales({join_parameters})
                VALUES ({join_encode})"""
            cursor.execute(query, values)
            sale_id = cursor.lastrowid

            for items in sales_items:
                # insert sale items

                cursor.execute(
                    """
                        INSERT INTO sales_items
                        (sale_id, product_id, unit_price, quantity, line_total)
                        VALUES(%s, %s, %s, %s, %s)
                    """,
                    (
                        sale_id,
                        items.product_id,
                        items.unit_price,
                        items.quantity,
                        items.line_total
                    )
                )

                # update products stock quantity
                cursor.execute(
                    """
                        UPDATE products 
                        SET stock_quantity = stock_quantity - %s
                        WHERE id = %s
                    """,
                    (items.quantity, items.product_id)
                )
            db.commit()

            return build_receipt(sale_id)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()

    


def update_sales_service(id, sales_data):
    db = connect_to_DB()
    result = {}
    update_fields = sales_data.model_dump(exclude_none=True)
    if not update_fields:
        raise HTTPException(status_code=404, detail='No field found to update')
    parameters = []
    values = []

    for key, value in update_fields.items():
        parameters.append(f'{key} = %s')
        values.append(value)
    
    # join the clauses to facilitate the querry
    join_parameters = ', '.join(parameters)
    
    query = """UPDATE sales 
    SET 
    {} WHERE id = %s
    """.format(join_parameters)
    values.append(id)

    with db.cursor() as cursor:
            cursor.execute(query, tuple(values))
            db.commit()
            result = get_sales_by_id_service(id)
    db.close()
    return result

def delete_sales_service(id):
    result = {}
    db = connect_to_DB()
    query = """DELETE FROM sales WHERE id = %s """
    with db.cursor() as cursor:
         cursor.execute(query, (id,))
         db.commit()
         rows_deleted = cursor.rowcount
         if rows_deleted != 0:
            result['Message'] = 'Deleting completed with success'
         else:
            raise HTTPException(status_code=404, detail='Element not found')
    db.close()
    return result

def log_reprint(sale_id:int, performed_by:int, approved_by:int):
    db = connect_to_DB()

    try:
        with db.cursor() as cursor:
            cursor.execute("""
                INSERT INTO receipt_reprints
                (sale_id, performed_by, approved_by)
                VALUES (%s, %s, %s)
            """, (sale_id, performed_by, approved_by))

            db.commit()

    finally:
        db.close()


def void_sale_service(sale_id:int, voided_by:int):
    sale = get_sales_by_id_service(sale_id)

    if not sale:
        raise HTTPException(status_code=404, detail="Sale not found")
    
    if sale['status'] != "completed":
        raise HTTPException(status_code=400, detail="Sale cannont be voided")
    
    restore_stock_for_sale(sale)
    mark_sale_voided(sale_id, voided_by)

    return get_sales_by_id_service(sale_id)


def restore_stock_for_sale(sale):
    db = connect_to_DB()
    cursor = db.cursor()

    try:

        for item in sale['sales_items']:
            qty = int(item['quantity'])
            product_id = int(item['product_id'])
            query = "UPDATE products SET stock_quantity = stock_quantity + %s WHERE id = %s"
            cursor.execute(query, (qty, product_id))
        db.commit()

    except Exception as e:
        db.rollback()
        print(f"Error updating stock: {e}")
        raise e
    finally:
        cursor.close()
        db.close()

def mark_sale_voided(sale_id:int, user_id:int):
    db = connect_to_DB()
    cursor = db.cursor()

    try:

        query = """
            UPDATE sales
            SET status = %s,
                voided_at = %s,
                voided_by= %s
            WHERE id = %s
            """
        status_value ='voided'
        cursor.execute(query, (status_value,
            datetime.now(timezone.utc),
            user_id,
            sale_id
        ))
        db.commit()
    except Exception as e:
        db.rollback()
        print(f"Error updating sales: {e}")
    finally:
        db.close()
        cursor.close()