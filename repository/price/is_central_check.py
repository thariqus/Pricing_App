from repository.mysql_connection import get_db_connection
from repository.query import get_ho_settings_query
import os
 
PRICE_DB = os.getenv("DB_P_NAME")
 
def is_central_check():
    con = None
    cursor = None
    try:
        # Database connection
        con = get_db_connection(PRICE_DB)
        cursor = con.cursor()
        # Execute query
        sel_query = get_ho_settings_query()
        cursor.execute(sel_query)
        ho_settings_data = cursor.fetchall()
 
        if not ho_settings_data:
            return {"IS_CENTRAL" : 0}
        return {"IS_CENTRAL" : ho_settings_data[0]['is_central']}
    except Exception as e:
        raise
 
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()