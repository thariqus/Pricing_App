import os
from dotenv import load_dotenv
from repository.mysql_connection import get_db_connection
from repository.query import create_pricing_database_query, create_table_query, create_version_table_query
 
 
from repository.tables import (
    PRICING_TABLE,
    PRICE_LOCATION,
    PRICING_DISTRIBUTION_CHANNEL,
    PRICING_PRIORITY,
    PRICING_CURRENCY,
    PRICING_TRANSPORTATION_ZONE,
    PRICING_UOM,
    PRICING_VERSION,
    LOG_MESSAGE,
    PRICING_SETTING,
    PRICING_SETTING_SITE,
    REPLICATION_VERSION,
    EXPIRED_LOG_MESSAGE,
    EXPIRED_PRICING_TABLE
    )
    
from repository.fields import (
    Pricing_Table,
    Pricing_Location,
    Pricing_Distribution_Channel,
    Pricing_Priority,
    Pricing_Currency,
    Pricing_Transportation_Zone,
    Pricing_UOM,
    Pricing_Version,
    log_message,
    Pricing_Setting,
    Pricing_Setting_Site,
    replication_version,
    expired_log_message,
    Expired_Pricing_Table
    )
 
from utils.log_error import logger
 
load_dotenv()
DB_NAME = os.getenv("DB_P_NAME")
 
 
def create_database():
    con = None
    try:
        con = get_db_connection()
        with con.cursor() as cursor:
            cursor.execute(create_pricing_database_query(DB_NAME))
        con.commit()
        logger.info("Database '%s' successfully created",DB_NAME)
    except Exception:
        logger.exception("Failed to create database '%s'",DB_NAME)
        raise
    finally:
        if con:
            con.close()
 
 
def create_pricing_table():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_table_query(PRICING_TABLE, Pricing_Table))
        con.commit()
        logger.info(
            "Table '%s' successfully created",PRICING_TABLE)
    except Exception:
        logger.exception("Failed to create table '%s'",PRICING_TABLE)
        raise
    finally:
        if con:
            con.close()
 
 
def create_pricing_location():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_table_query(PRICE_LOCATION,Pricing_Location))
        con.commit()
        logger.info("Table '%s' successfully created",PRICE_LOCATION)
    except Exception:
        logger.exception("Failed to create table '%s'",PRICE_LOCATION)
        raise
    finally:
        if con:
            con.close()
 
 
def create_pricing_distribution_channel():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_table_query(PRICING_DISTRIBUTION_CHANNEL,Pricing_Distribution_Channel))
        con.commit()
        logger.info("Table '%s' successfully created",PRICING_DISTRIBUTION_CHANNEL)
    except Exception:
        logger.exception("Failed to create table '%s'",PRICING_DISTRIBUTION_CHANNEL)
        raise
    finally:
        if con:
            con.close()
 
 
def create_pricing_priority():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_table_query(PRICING_PRIORITY,Pricing_Priority))
        con.commit()
        logger.info("Table '%s' successfully created",PRICING_PRIORITY)
    except Exception:
        logger.exception("Failed to create table '%s'",PRICING_PRIORITY)
        raise
    finally:
        if con:
            con.close()
 
 
def create_pricing_currency():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_table_query(PRICING_CURRENCY,Pricing_Currency))
        con.commit()
        logger.info("Table '%s' successfully created",PRICING_CURRENCY)
    except Exception:
        logger.exception("Failed to create table '%s'",PRICING_CURRENCY)
        raise
    finally:
        if con:
            con.close()
 
 
def create_pricing_transportation_zone():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_table_query(PRICING_TRANSPORTATION_ZONE,Pricing_Transportation_Zone))
        con.commit()
        logger.info("Table '%s' successfully created",PRICING_TRANSPORTATION_ZONE)
    except Exception:
        logger.exception("Failed to create table '%s'",PRICING_TRANSPORTATION_ZONE)
        raise
    finally:
        if con:
            con.close()
 
 
def create_pricing_uom():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_table_query(PRICING_UOM,Pricing_UOM))
        con.commit()
        logger.info("Table '%s' successfully created",PRICING_UOM)
    except Exception:
        logger.exception("Failed to create table '%s'",PRICING_UOM)
        raise
    finally:
        if con:
            con.close()
 
 
def create_pricing_version():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_version_table_query(PRICING_VERSION, Pricing_Version))
        con.commit()
        logger.info("Table '%s' successfully created", PRICING_VERSION)
    except Exception:
        logger.exception("Failed to create table '%s'", PRICING_VERSION)
        raise
    finally:
        if con:
            con.close()
 
def create_log_message():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_table_query(LOG_MESSAGE,log_message))
        con.commit()
        logger.info("Table '%s' successfully created",LOG_MESSAGE)
    except Exception:
        logger.exception("Failed to create table '%s'",LOG_MESSAGE)
        raise
    finally:
        if con:
            con.close()
 
def create_replication_version():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_table_query(REPLICATION_VERSION,replication_version))
        con.commit()
        logger.info("Table '%s' successfully created",REPLICATION_VERSION)
    except Exception:
        logger.exception("Failed to create table '%s'",REPLICATION_VERSION)
        raise
    finally:
        if con:
            con.close()
 
 
def create_pricing_setting_tables():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_table_query(PRICING_SETTING, Pricing_Setting))
            cursor.execute(create_table_query(PRICING_SETTING_SITE, Pricing_Setting_Site))
        con.commit()
        logger.info("Tables '%s' and '%s' successfully created", PRICING_SETTING, PRICING_SETTING_SITE)
    except Exception:
        logger.exception("Failed to create tables '%s' and '%s'", PRICING_SETTING, PRICING_SETTING_SITE)
        raise
    finally:
        if con:
            con.close()
 
def create_expired_log_message():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_table_query(EXPIRED_LOG_MESSAGE,expired_log_message))
        con.commit()
        logger.info("Table '%s' successfully created",EXPIRED_LOG_MESSAGE)
    except Exception:
        logger.exception("Failed to create table '%s'",EXPIRED_LOG_MESSAGE)
        raise
    finally:
        if con:
            con.close()
 
def create_expired_pricing_table():
    con = None
    try:
        con = get_db_connection(DB_NAME)
        with con.cursor() as cursor:
            cursor.execute(create_table_query(EXPIRED_PRICING_TABLE,Expired_Pricing_Table))
        con.commit()
        logger.info("Table '%s' successfully created",EXPIRED_PRICING_TABLE)
    except Exception:
        logger.exception("Failed to create table '%s'",EXPIRED_PRICING_TABLE)
        raise
    finally:
        if con:
            con.close()
 
 
if __name__ == "__main__":
    create_database()
    create_pricing_table()
    create_pricing_location()
    create_pricing_distribution_channel()
    create_pricing_priority()
    create_pricing_currency()
    create_pricing_transportation_zone()
    create_pricing_uom()
    create_pricing_version()
    create_log_message()
    create_pricing_setting_tables()
    create_replication_version()
    create_expired_log_message()
    create_expired_pricing_table()