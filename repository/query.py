from repository.tables import LOG_MESSAGE
from data.structure.combination_rule import FIELD_MAP


# Database Creation query for Pricing and Discount
def create_pricing_database_query(db_name):
    return f"CREATE DATABASE IF NOT EXISTS {db_name}"

def create_table_query(table_name, table_definition):
    columns = []
    indexes = []
    for field_name, definition in table_definition.items():
        if field_name == "indexes":
            for index_name, index_definition in definition.items():
                index_type = index_definition.get("type", "INDEX")
                index_columns = index_definition["columns"]
                columns_list = ", ".join(index_columns)
                if index_type == "UNIQUE":
                    indexes.append(
                        f"UNIQUE KEY {index_name} ({columns_list})"
                    )
                else:
                    indexes.append(
                        f"KEY {index_name} ({columns_list})"
                    )
            continue
        if field_name in ("engine", "charset"):
            continue
        column_sql = f"{field_name} {definition['type']}"
        if definition.get("not_null"):
            column_sql += " NOT NULL"
        if definition.get("auto_increment"):
            column_sql += " AUTO_INCREMENT"
        if definition.get("primary_key"):
            column_sql += " PRIMARY KEY"
        if "default" in definition:
            column_sql += f" DEFAULT {definition['default']}"
        if "on_update" in definition:
            column_sql += f" ON UPDATE {definition['on_update']}"
        columns.append(column_sql)
    columns.extend(indexes)
    engine = table_definition.get(
        "engine",
        "InnoDB"
    )
    charset = table_definition.get(
        "charset",
        "utf8mb4"
    )
    columns_sql = ",\n            ".join(columns)
    query = f"""
        CREATE TABLE IF NOT EXISTS {table_name} (

            {columns_sql}

        ) ENGINE={engine} DEFAULT CHARSET={charset}
    """
    return query

#Sub Master Table Creation Query for Pricing
def create_pricing_table_query(table_name):
    return f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            id INT AUTO_INCREMENT PRIMARY KEY,
            active BOOLEAN DEFAULT 1,
            condition_type VARCHAR(100),
            item_no VARCHAR(100),
            customer VARCHAR(100),
            customer_grp INT,
            customer_hierarchy INT,
            distribution_channel_code INT,
            location_code INT,
            priority INT,
            currency VARCHAR(100),
            sales_price FLOAT,
            uom VARCHAR(100),
            minimum_quantity INT,
            starting_date DATETIME,
            ending_date DATETIME,
            lower_limit FLOAT,
            upper_limit FLOAT,
            transportation_zone_code VARCHAR(100),
            map VARCHAR(100),
            change_type VARCHAR(100),
            updated_from_sap BOOLEAN,
            sales_division_code INT,
            offer_article BOOLEAN,
            price_with_tax FLOAT,
            tax_percent FLOAT,
            KEY idx_item_uom (item_no, uom),
            KEY idx_dates (starting_date, ending_date)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """

def create_pricing_location_query():
    return f"""
            CREATE TABLE IF NOT EXISTS pricing_location (

                id INT AUTO_INCREMENT PRIMARY KEY,

                location INT NOT NULL,

                is_active TINYINT(1) NOT NULL DEFAULT 1,

                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,

                UNIQUE KEY uq_location (location),

                KEY idx_location_active (location, is_active)

            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """

def create_pricing_distribution_channel_query():
    return f"""
            CREATE TABLE IF NOT EXISTS pricing_distribution_channel (

                id INT AUTO_INCREMENT PRIMARY KEY,

                distribution_channel_code VARCHAR(20) NOT NULL,

                is_active TINYINT(1) NOT NULL DEFAULT 1,

                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,

                UNIQUE KEY uq_distribution_channel (
                    distribution_channel_code
                ),

                KEY idx_distribution_channel_active (
                    distribution_channel_code,
                    is_active
                )

            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """

def create_pricing_priority_query():
    return f"""
            CREATE TABLE IF NOT EXISTS pricing_priority (

                id INT AUTO_INCREMENT PRIMARY KEY,

                priority INT NOT NULL,

                is_active TINYINT(1) NOT NULL DEFAULT 1,

                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,

                UNIQUE KEY uq_priority (priority),

                KEY idx_priority_active (
                    priority,
                    is_active
                )

            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """

def create_pricing_currency_query():
    return f"""
            CREATE TABLE IF NOT EXISTS pricing_currency (

                id INT AUTO_INCREMENT PRIMARY KEY,

                currency VARCHAR(20) NOT NULL,

                is_active TINYINT(1) NOT NULL DEFAULT 1,

                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,

                UNIQUE KEY uq_currency (currency),

                KEY idx_currency_active (
                    currency,
                    is_active
                )

            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """

def create_pricing_transportation_zone_query():
    return f"""
            CREATE TABLE IF NOT EXISTS pricing_transportation_zone (

                id INT AUTO_INCREMENT PRIMARY KEY,

                transportation_zone_code VARCHAR(20) NOT NULL,

                is_active TINYINT(1) NOT NULL DEFAULT 1,

                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,

                UNIQUE KEY uq_transportation_zone (
                    transportation_zone_code
                ),

                KEY idx_transportation_zone_active (
                    transportation_zone_code,
                    is_active
                )

            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """

def create_pricing_uom_query():
    return f"""
            CREATE TABLE IF NOT EXISTS pricing_uom (

                id INT AUTO_INCREMENT PRIMARY KEY,

                UOM VARCHAR(20) NOT NULL,

                is_active TINYINT(1) NOT NULL DEFAULT 1,

                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,

                UNIQUE KEY uq_uom (UOM),

                KEY idx_uom_active (
                    UOM,
                    is_active
                )

            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """

def create_version_table_query(table_name, version_table_definition):
    columns = []
    for field_name, definition in version_table_definition.items():
        column_sql = f"{field_name} {definition['type']}"
        if definition.get("not_null"):
            column_sql += " NOT NULL"
        if definition.get("auto_increment"):
            column_sql += " AUTO_INCREMENT"
        if definition.get("primary_key"):
            column_sql += " PRIMARY KEY"
        if "default" in definition:
            column_sql += f" DEFAULT {definition['default']}"
        columns.append(column_sql)

    columns_sql = ",\n            ".join(columns)
    return f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            {columns_sql}
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """     

def get_version_record_count_query(version_id):
    sql_query = """
        SELECT COUNT(*) AS cnt
        FROM PRICING_TABLE
        WHERE version_id = %s
    """
    return sql_query, (version_id,)

def get_version_record_count_query_discount(version_id):
    sql_query = """
        SELECT COUNT(*) AS cnt
        FROM DISCOUNT_TABLE
        WHERE version_id = %s
    """
    return sql_query, (version_id,)

def insert_log_message_query(entry):
    sql_query = f"""
        INSERT INTO {LOG_MESSAGE}
            (custom_message, response_message, source, `type`, site_details,
             message_code, log_status, info, error, ipaddress)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    params = (
        entry["custom_message"],
        entry["response_message"],
        entry["source"],
        entry["type"],
        entry["site_details"],
        entry["message_code"],
        entry["log_status"],
        entry["info"],
        entry["error"],
        entry["ipaddress"],
    )
    return sql_query, params

#Sub Master Table Creation Query for Discount
def create_discount_table_query(table_name):
    return f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            id INT AUTO_INCREMENT PRIMARY KEY,
            active BOOLEAN DEFAULT 1,
            condition_type VARCHAR(100),
            item_no VARCHAR(100),
            customer VARCHAR(100),
            customer_grp INT,
            customer_hierarchy INT,
            distribution_channel_code INT,
            location_code INT,
            priority INT,
            currency VARCHAR(100),
            sales_price FLOAT,
            uom VARCHAR(100),
            minimum_quantity INT,
            starting_date DATE,
            ending_date DATE,
            lower_limit FLOAT,
            upper_limit FLOAT,
            transportation_zone_code VARCHAR(100),
            map VARCHAR(100),
            change_type VARCHAR(100),
            updated_from_sap BOOLEAN,
            sales_division_code INT,
            offer_article BOOLEAN,
            price_with_tax FLOAT,
            tax_percent FLOAT,
            KEY idx_item_uom (item_no, uom),
            KEY idx_dates (starting_date, ending_date)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """

def create_discount_location_query():
    return f"""
            CREATE TABLE IF NOT EXISTS discount_location (

                id INT AUTO_INCREMENT PRIMARY KEY,

                location INT NOT NULL,

                is_active TINYINT(1) NOT NULL DEFAULT 1,

                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,

                UNIQUE KEY uq_location (location),

                KEY idx_location_active (location, is_active)

            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """

def create_discount_distribution_channel_query():
    return f"""
            CREATE TABLE IF NOT EXISTS discount_distribution_channel (

                id INT AUTO_INCREMENT PRIMARY KEY,

                distribution_channel_code VARCHAR(20) NOT NULL,

                is_active TINYINT(1) NOT NULL DEFAULT 1,

                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,

                UNIQUE KEY uq_distribution_channel (
                    distribution_channel_code
                ),

                KEY idx_distribution_channel_active (
                    distribution_channel_code,
                    is_active
                )

            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """

def create_discount_priority_query():
    return f"""
            CREATE TABLE IF NOT EXISTS discount_priority (

                id INT AUTO_INCREMENT PRIMARY KEY,

                priority INT NOT NULL,

                is_active TINYINT(1) NOT NULL DEFAULT 1,

                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,

                UNIQUE KEY uq_priority (priority),

                KEY idx_priority_active (
                    priority,
                    is_active
                )

            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """

def create_discount_currency_query():
    return f"""
            CREATE TABLE IF NOT EXISTS discount_currency (

                id INT AUTO_INCREMENT PRIMARY KEY,

                currency VARCHAR(20) NOT NULL,

                is_active TINYINT(1) NOT NULL DEFAULT 1,

                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,

                UNIQUE KEY uq_currency (currency),

                KEY idx_currency_active (
                    currency,
                    is_active
                )

            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """

def create_discount_transportation_zone_query():
    return f"""
            CREATE TABLE IF NOT EXISTS discount_transportation_zone (

                id INT AUTO_INCREMENT PRIMARY KEY,

                transportation_zone_code VARCHAR(20) NOT NULL,

                is_active TINYINT(1) NOT NULL DEFAULT 1,

                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,

                UNIQUE KEY uq_transportation_zone (
                    transportation_zone_code
                ),

                KEY idx_transportation_zone_active (
                    transportation_zone_code,
                    is_active
                )

            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """

def create_discount_uom_query():
    return f"""
            CREATE TABLE IF NOT EXISTS discount_uom (

                id INT AUTO_INCREMENT PRIMARY KEY,

                UOM VARCHAR(20) NOT NULL,

                is_active TINYINT(1) NOT NULL DEFAULT 1,

                created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,

                UNIQUE KEY uq_uom (UOM),

                KEY idx_uom_active (
                    UOM,
                    is_active
                )

            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """

#Querys for Pricing
def select_all_prices(page, limit):
    offset = (page - 1) * limit
    sql_query = """
        SELECT
            id,
            active,
            condition_type,
            item_no,
            customer,
            customer_grp,
            customer_hierarchy,
            distribution_channel_code,
            location_code,
            priority,
            currency,
            sales_price,
            uom,
            minimum_quantity,
            starting_date,
            ending_date,
            lower_limit,
            upper_limit,
            transportation_zone_code,
            map,
            change_type,
            updated_from_sap,
            sales_division_code,
            offer_article,
            price_with_tax,
            tax_percent,
            version_id,
            created,
            updated,
            sales_organization_code
        FROM PRICING_TABLE
        ORDER BY active DESC
        LIMIT %s OFFSET %s
    """
    count_query = """
        SELECT COUNT(*) AS total
        FROM PRICING_TABLE
    """

    return sql_query, count_query, (limit, offset)

def select_all_expired_prices(page, limit):
    offset = (page - 1) * limit
    sql_query = """
        SELECT
            id,
            active,
            condition_type,
            item_no,
            customer,
            customer_grp,
            customer_hierarchy,
            distribution_channel_code,
            location_code,
            priority,
            currency,
            sales_price,
            uom,
            minimum_quantity,
            starting_date,
            ending_date,
            lower_limit,
            upper_limit,
            transportation_zone_code,
            map,
            change_type,
            updated_from_sap,
            sales_division_code,
            offer_article,
            price_with_tax,
            tax_percent,
            version_id,
            created,
            updated,
            sales_organization_code
        FROM EXPIRED_PRICING_TABLE
        ORDER BY active DESC
        LIMIT %s OFFSET %s
    """
    count_query = """
        SELECT COUNT(*) AS total
        FROM EXPIRED_PRICING_TABLE
    """

    return sql_query, count_query, (limit, offset)

def select_log_message(page, limit):
    offset = (page - 1) * limit
    sql_query = """
        SELECT
            id,
            custom_message,
            response_message,
            source,
            type,
            ipaddress,
            site_details,
            message_code,
            log_status,
            info,
            error,
            created_at
        FROM log_message
        ORDER BY created_at DESC
        LIMIT %s OFFSET %s
    """

    return sql_query, (limit, offset)

def insert_price_query(data):
    sql_query = """
        INSERT INTO PRICING_TABLE (
            active,
            condition_type,
            item_no,
            customer,
            customer_grp,
            customer_hierarchy,
            distribution_channel_code,
            location_code,
            priority,
            currency,
            sales_price,
            uom,
            minimum_quantity,
            starting_date,
            ending_date,
            lower_limit,
            upper_limit,
            transportation_zone_code,
            map,
            change_type,
            updated_from_sap,
            sales_division_code,
            offer_article,
            price_with_tax,
            tax_percent,
            version_id,
            sales_organization_code
        )
        VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s
        )
    """
    params = (
        data.get("active"),
        data.get("condition_type"),
        data.get("item_no"),
        data.get("customer_no"),
        data.get("customer_group"),
        data.get("customer_hierarchy"),
        data.get("distribution_channel_code"),
        data.get("location_code"),
        data.get("priority"),
        data.get("currency"),
        data.get("sales_price"),
        data.get("uom"),
        data.get("minimum_quantity"),
        data.get("starting_date"),
        data.get("ending_date"),
        data.get("lower_limit"),
        data.get("upper_limit"),
        data.get("transportation_zone_code"),
        data.get("map"),
        data.get("change_type"),
        data.get("updated_from_sap"),
        data.get("sales_division_code"),
        data.get("offer_article"),
        data.get("price_with_tax"),
        data.get("tax_percent"),
        data.get("version_id"),
        data.get("sales_organization_code"),
    )
    return sql_query, params

def update_price(price_id, data):

    allowed_fields = {
        "active",
        "condition_type",
        "item_no",
        "customer",
        "customer_grp",
        "customer_hierarchy",
        "distribution_channel_code",
        "location_code",
        "priority",
        "currency",
        "sales_price",
        "uom",
        "minimum_quantity",
        "starting_date",
        "ending_date",
        "lower_limit",
        "upper_limit",
        "transportation_zone_code",
        "map",
        "change_type",
        "updated_from_sap",
        "sales_division_code",
        "offer_article",
        "price_with_tax",
        "tax_percent",
        "version_id"
    }
    update_fields = {
        key: value
        for key, value in data.items()
        if key in allowed_fields
    }
    if not update_fields:
        raise ValueError(
            "No valid fields provided for update"
        )
    set_clause = ", ".join(
        f"{field} = %s"
        for field in update_fields
    )
    sql_query = f"""
        UPDATE PRICING_TABLE
        SET {set_clause}
        WHERE id = %s
    """
    params = list(update_fields.values())
    params.append(price_id)
    return sql_query, tuple(params)
 
def check_price_exists(price_id):
    sql_query = """
        SELECT id
        FROM PRICING_TABLE
        WHERE id = %s
    """
    params = (price_id,)
    return sql_query, params
 
def filter_prices(data, page=1, limit=500):
    FILTERABLE = {
        "condition_type",
        "item_no",
        "customer",
        "customer_grp",
        "customer_hierarchy",
        "distribution_channel_code",
        "location_code",
        "priority",
        "currency",
        "sales_price",
        "uom",
        "minimum_quantity",
        "lower_limit",
        "upper_limit",
        "transportation_zone_code",
        "offer_article",
        "map",
        "change_type",
        "updated_from_sap",
        "sales_division_code",
        "price_with_tax",
        "tax_percent",
    }
    RANGE_FILTERS = {
        "sales_price":      ">=",
        "lower_limit":      ">=",
        "upper_limit":      "<=",
        "minimum_quantity": ">=",
    }
    SORTABLE = {"item_no", "sales_price", "starting_date", "ending_date"}
    where = []
    params = []
    item_no = data.get("item_no")
    if item_no:
        if isinstance(item_no, str):
            item_no = [item_no]
        values = [str(v).strip() for v in item_no if str(v).strip()]
        if values:
            where.append(
                "item_no IN (" + ",".join(["%s"] * len(values)) + ")"
            )
            params.extend(values)
    active = data.get("active")
    if active in ("true", True, 1, "1"):
        where.append("active = 1")
    elif active in ("false", False, 0, "0"):
        where.append("active = 0")
    filters = data.get("filters") or {}
    for column, value in filters.items():
        if column in ("starting_date", "ending_date"):
            continue   
        if column not in FILTERABLE:
            continue
        if value is None or str(value).strip() == "":
            continue
        operator = RANGE_FILTERS.get(column, "=")
        where.append(f"{column} {operator} %s")
        params.append(value)
    if filters.get("starting_date"):
        where.append("starting_date >= %s")
        params.append(filters["starting_date"])
    if filters.get("ending_date"):
        where.append("ending_date <= %s")
        params.append(filters["ending_date"])
    where_sql = (" WHERE " + " AND ".join(where)) if where else ""
    sort_by = data.get("sort_by")
    order_sql = (
        f" ORDER BY {sort_by}" if sort_by in SORTABLE else " ORDER BY item_no"
    )
    count_sql = f"SELECT COUNT(*) AS total FROM PRICING_TABLE{where_sql}"
    select_sql = (
        f"SELECT * FROM PRICING_TABLE{where_sql}{order_sql} LIMIT %s OFFSET %s"
    )
    select_params = params + [limit, (page - 1) * limit]
    return select_sql, count_sql, select_params, params

def deactive_exp_price_items():
    sql_query = """
        update PRICING_TABLE set active = false where ending_date < %s AND active = true
    """
    return sql_query

def check_pending_active_items():
    sql_query = """
        select count(*) as pending_count from PRICING_TABLE where 
        active = false and
        starting_date <= %s and
        ending_date > %s
    """
    return sql_query

def active_valid_price_items():
    sql_query = """
        update PRICING_TABLE set active = true where starting_date = %s AND active = false
    """
    return sql_query

def get_item_price_details():
    sql_query = """
        SELECT
            id,
            active,
            condition_type,
            item_no,
            customer,
            customer_grp,
            customer_hierarchy,
            distribution_channel_code,
            location_code,
            priority,
            currency,
            sales_price,
            uom,
            minimum_quantity,
            starting_date,
            ending_date,
            lower_limit,
            upper_limit,
            transportation_zone_code,
            map,
            change_type,
            updated_from_sap,
            sales_division_code,
            offer_article,
            price_with_tax,
            tax_percent,
            version_id,
            created,
            updated,
            sales_organization_code
        FROM PRICING_TABLE
        WHERE priority = %s
    """
    return sql_query

def insert_version_query(data):
    sql_query = """
        INSERT INTO pricing_version (
            id,
            file_name,
            record_count,
            uploaded_by
        )
        VALUES (%s, %s, %s, %s)
    """
    params = (
        data.get("id"),
        data.get("file_name"),
        data.get("record_count", 0),
        data.get("uploaded_by"),
    )
    return sql_query, params

def get_latest_version_id_query():
    return """
        SELECT id AS version_id
        FROM pricing_version
        ORDER BY id DESC
        LIMIT 1
    """

def get_latest_version_id_query_discount():
    return """
        SELECT id AS version_id
        FROM pricing_version
        ORDER BY id DESC
        LIMIT 1
    """

def get_pending_activation_query():
    """Params: (now, now)"""
    return """
        SELECT
            id,
            active,
            condition_type,
            item_no,
            customer,
            customer_grp,
            customer_hierarchy,
            distribution_channel_code,
            location_code,
            priority,
            currency,
            sales_price,
            uom,
            minimum_quantity,
            starting_date,
            ending_date,
            lower_limit,
            upper_limit,
            transportation_zone_code,
            map,
            change_type,
            updated_from_sap,
            sales_division_code,
            offer_article,
            price_with_tax,
            tax_percent,
            version_id,
            created,
            updated,
            sales_organization_code
        FROM PRICING_TABLE
        WHERE active = 0
          AND starting_date <= %s
          AND ending_date >= %s
    """

def get_pending_discount_activation_query():
    sql = """
        SELECT *
        FROM DISCOUNT_TABLE
        WHERE active = 0
          AND starting_date <= %s
          AND ending_date >= %s
    """
    return sql

def deactivate_expired_discounts(cursor, current_date):
    query = """
        UPDATE DISCOUNT_TABLE
        SET active = 0
        WHERE active = 1
          AND ending_date IS NOT NULL
          AND ending_date < %s
    """

    cursor.execute(query, (current_date,))
    return cursor.rowcount

def deactivate_upcoming_discounts(cursor, current_date):
    query = """
        UPDATE DISCOUNT_TABLE
        SET active = 0
        WHERE active = 1
          AND starting_date IS NOT NULL
          AND starting_date > %s
    """

    cursor.execute(query, (current_date,))
    return cursor.rowcount


# indexing query
# ALTER TABLE PRICING_TABLE ADD INDEX IF NOT EXISTS idx_active_dates (active, starting_date, ending_date);

def get_active_same_combination_discount_query(row, combination):
    """Active discounts with the same combination as `row` (a DISCOUNT_TABLE record)."""
    where, where_params = discount_combination_where(
        combination, [row.get(column) for column in combination]
    )
    sql_query = f"""
        SELECT *
        FROM DISCOUNT_TABLE
        WHERE active = 1
          AND id <> %s
          AND {where}
    """
    return sql_query, (row["id"],) + where_params

def get_active_same_combination_query(row, combination):
    """Fetch prices with the same combination."""
    where = " AND ".join(
        f"`{column}` <=> %s" for column in combination
    )
    sql_query = f"""
        SELECT
            id,
            active,
            condition_type,
            item_no,
            customer,
            customer_grp,
            customer_hierarchy,
            distribution_channel_code,
            location_code,
            priority,
            currency,
            sales_price,
            uom,
            minimum_quantity,
            starting_date,
            ending_date,
            lower_limit,
            upper_limit,
            transportation_zone_code,
            version_id,
            sales_organization_code
        FROM PRICING_TABLE
        WHERE {where}
    """
    params = tuple(
        next(
            (row[key] for key in keys if key in row),
            None
        )
        for column, keys in combination.items()
    )
    return sql_query, params

def deactivate_price_by_ids_query(ids):
    placeholders = ", ".join(["%s"] * len(ids))
    return f"""
        UPDATE PRICING_TABLE
        SET active = 0
        WHERE active = 1
          AND id IN ({placeholders})
    """, tuple(ids)

def deactivate_discount_by_ids_query(ids):
    placeholders = ", ".join(["%s"] * len(ids))
    return f"""
        UPDATE DISCOUNT_TABLE
        SET active = 0
        WHERE active = 1
          AND id IN ({placeholders})
    """, tuple(ids)

def activate_price_by_id_query(price_id, version_id):
    return """
        UPDATE PRICING_TABLE
        SET active = 1,
        version_id = %s
        WHERE active = 0
          AND id = %s
    """, (version_id, price_id,)

def activate_discount_by_id_query(discount_id):
    return """
        UPDATE DISCOUNT_TABLE
        SET active = 1
        WHERE active = 0
          AND id = %s
    """, (discount_id,)

def get_prices_from_version_query(version_id, site_code, skip=0):
    sql_query = """
        SELECT
            id,
            active,
            condition_type,
            item_no,
            customer,
            customer_grp,
            customer_hierarchy,
            distribution_channel_code,
            location_code,
            priority,
            currency,
            sales_price,
            uom,
            minimum_quantity,
            starting_date,
            ending_date,
            lower_limit,
            upper_limit,
            transportation_zone_code,
            map,
            change_type,
            updated_from_sap,
            sales_division_code,
            offer_article,
            price_with_tax,
            tax_percent,
            version_id,
            created,
            updated,
            sales_organization_code
        FROM PRICING_TABLE
        WHERE version_id > %s
        AND active = 1
        AND (location_code = %s OR location_code IS NULL)
        ORDER BY version_id, id
        LIMIT 18446744073709551615 OFFSET %s
    """
    return sql_query, (version_id, site_code, skip)


STORE_PRICE_COLUMNS = [
    "condition_type", "item_no", "customer", "customer_grp", "customer_hierarchy",
    "distribution_channel_code", "location_code", "priority", "currency",
    "sales_price", "uom", "minimum_quantity", "starting_date", "ending_date",
    "lower_limit", "upper_limit", "transportation_zone_code", "map", "change_type",
    "updated_from_sap", "sales_division_code", "offer_article", "price_with_tax",
    "tax_percent", "version_id", "sales_organization_code",
]

def get_discounts_from_version_query(version_id, site_code, skip=0):
    """HO side: active rows a store should pull. A blank location_code applies to every store."""
    sql_query = """
        SELECT *
        FROM DISCOUNT_TABLE
        WHERE version_id > %s
          AND active = 1
          AND (location_code = %s OR location_code IS NULL OR location_code = '')
        ORDER BY version_id, id
        LIMIT 18446744073709551615 OFFSET %s
    """
    return sql_query, (version_id, str(site_code or ""), skip)

STORE_DISCOUNT_COLUMNS = [
    "condition_type", "item_no", "customer", "customer_grp", "customer_hierarchy",
    "distribution_channel_code", "location_code", "priority", "currency",
    "sales_price", "uom", "minimum_quantity", "starting_date", "ending_date",
    "lower_limit", "upper_limit", "transportation_zone_code", "map", "change_type",
    "updated_from_sap", "sales_division_code", "offer_article", "price_with_tax",
    "tax_percent", "version_id", "ho_id",
]


# ---- Store side discount replication ----

def get_max_discount_id_query():
    return "SELECT COALESCE(MAX(id), 0) AS max_id FROM DISCOUNT_TABLE", ()

def get_discount_version_record_count_query(version_id):
    return """
        SELECT COUNT(*) AS cnt
        FROM DISCOUNT_TABLE
        WHERE version_id = %s
    """, (version_id,)

def store_activate_started_discount_query(after_id):
    return """
        UPDATE DISCOUNT_TABLE
        SET active = 1
        WHERE id > %s
          AND starting_date <= NOW()
          AND ending_date >= NOW()
    """, (after_id,)

def store_deactivate_old_discount_query(after_id):
    return """
        UPDATE DISCOUNT_TABLE old_d
        JOIN DISCOUNT_TABLE new_d
          ON  new_d.item_no                   =   old_d.item_no
          AND new_d.uom                       =   old_d.uom
          AND new_d.condition_type            <=> old_d.condition_type
          AND new_d.priority                  <=> old_d.priority
          AND new_d.customer                  <=> old_d.customer
          AND new_d.customer_grp              <=> old_d.customer_grp
          AND new_d.customer_hierarchy        <=> old_d.customer_hierarchy
          AND new_d.distribution_channel_code <=> old_d.distribution_channel_code
          AND new_d.location_code             <=> old_d.location_code
          AND new_d.transportation_zone_code  <=> old_d.transportation_zone_code
          AND new_d.id > old_d.id
        SET old_d.active = 0
        WHERE new_d.id > %s
          AND new_d.active = 1
          AND old_d.active = 1
    """, (after_id,)

def store_upsert_discount_versions_query(after_id):
    return """
        INSERT INTO DISCOUNT_VERSION (id, file_name, record_count)
        SELECT version_id, 'replication', COUNT(*)
        FROM DISCOUNT_TABLE
        WHERE id > %s
        GROUP BY version_id
        ON DUPLICATE KEY UPDATE record_count = record_count + VALUES(record_count)
    """, (after_id,)

def get_max_price_id_query():
    return "SELECT COALESCE(MAX(id), 0) AS max_id FROM PRICING_TABLE", ()

def store_insert_discount_query():
    columns = ", ".join(STORE_DISCOUNT_COLUMNS)
    placeholders = ", ".join(["%s"] * len(STORE_DISCOUNT_COLUMNS))
    return f"INSERT INTO DISCOUNT_TABLE ({columns}, active) VALUES ({placeholders}, 0)"

def store_insert_price_query():
    columns = ", ".join(STORE_PRICE_COLUMNS)
    placeholders = ", ".join(["%s"] * (len(STORE_PRICE_COLUMNS) + 1))

    return f"""
        INSERT INTO PRICING_TABLE ({columns}, active)
        VALUES ({placeholders})
    """

def store_activate_started_query(after_id):
    sql_query = """
        UPDATE PRICING_TABLE
        SET active = 1
        WHERE id > %s
          AND starting_date <= NOW()
    """
    return sql_query, (after_id,)

def store_deactivate_old_query(after_id):
    sql_query = """
        UPDATE PRICING_TABLE old_p
        JOIN PRICING_TABLE new_p
          ON  new_p.item_no                   =   old_p.item_no
          AND new_p.uom                       =   old_p.uom
          AND new_p.condition_type            <=> old_p.condition_type
          AND new_p.priority                  <=> old_p.priority
          AND new_p.customer                  <=> old_p.customer
          AND new_p.customer_grp              <=> old_p.customer_grp
          AND new_p.customer_hierarchy        <=> old_p.customer_hierarchy
          AND new_p.distribution_channel_code <=> old_p.distribution_channel_code
          AND new_p.location_code             <=> old_p.location_code
          AND new_p.transportation_zone_code  <=> old_p.transportation_zone_code
          AND new_p.id > old_p.id
        SET old_p.active = 0
        WHERE new_p.id > %s
          AND new_p.active = 1
          AND old_p.active = 1
    """
    return sql_query, (after_id,)

def store_upsert_versions_query(after_id):
    sql_query = """
        INSERT INTO pricing_version (id, file_name, record_count)
        SELECT version_id, 'replication', COUNT(*)
        FROM PRICING_TABLE
        WHERE id > %s
        GROUP BY version_id
        ON DUPLICATE KEY UPDATE record_count = record_count + VALUES(record_count)
    """
    return sql_query, (after_id,)
#ALTER TABLE PRICING_TABLE ADD INDEX IF NOT EXISTS idx_version_id (version_id); 


#Querys for Discount
def active_clause(value):
    """Return a SQL fragment for the Active dropdown. 'All' or blank adds no condition."""
    normalized = str(value or "").strip().lower().replace(" ", "")
    if normalized in ("active", "true", "1", "yes"):
        return " AND active = 1"
    if normalized in ("inactive", "false", "0", "no"):
        return " AND (active = 0 OR active IS NULL)"
    return ""

def select_all_discounts(page, limit, active=None):
    offset = (page - 1) * limit
    sql_query = f"""
        SELECT *
        FROM DISCOUNT_TABLE
        WHERE TRUE{active_clause(active)}
        ORDER BY item_no
        LIMIT %s OFFSET %s
    """
    return sql_query, (limit, offset)
 
def insert_discount_query(data):
    sql_query = """
        INSERT INTO DISCOUNT_TABLE (
            active,
            condition_type,
            item_no,
            customer,
            customer_grp,
            customer_hierarchy,
            distribution_channel_code,
            location_code,
            priority,
            currency,
            sales_price,
            uom,
            minimum_quantity,
            starting_date,
            ending_date,
            lower_limit,
            upper_limit,
            transportation_zone_code,
            map,
            change_type,
            updated_from_sap,
            sales_division_code,
            offer_article,
            price_with_tax,
            tax_percent,
            version_id
        )
        VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s
        )
    """
    params = (
        data.get("active"),
        data.get("condition_type"),
        data.get("item_no"),
        data.get("customer"),
        data.get("customer_grp"),
        data.get("customer_hierarchy"),
        data.get("distribution_channel_code"),
        data.get("location_code"),
        data.get("priority"),
        data.get("currency"),
        data.get("sales_price"),
        data.get("uom"),
        data.get("minimum_quantity"),
        data.get("starting_date"),
        data.get("ending_date"),
        data.get("lower_limit"),
        data.get("upper_limit"),
        data.get("transportation_zone_code"),
        data.get("map"),
        data.get("change_type"),
        data.get("updated_from_sap"),
        data.get("sales_division_code"),
        data.get("offer_article"),
        data.get("price_with_tax"),
        data.get("tax_percent"),
        data.get("version_id"),
    )
    return sql_query, params
  
def update_discount(discount_id, data):
    sql_query = """
        UPDATE DISCOUNT_TABLE
        SET
            active = %s,
            condition_type = %s,
            item_no = %s,
            customer = %s,
            customer_grp = %s,
            customer_hierarchy = %s,
            distribution_channel_code = %s,
            location_code = %s,
            priority = %s,
            currency = %s,
            sales_price = %s,
            uom = %s,
            minimum_quantity = %s,
            starting_date = %s,
            ending_date = %s,
            lower_limit = %s,
            upper_limit = %s,
            transportation_zone_code = %s,
            map = %s,
            change_type = %s,
            updated_from_sap = %s,
            sales_division_code = %s,
            offer_article = %s,
            price_with_tax = %s,
            tax_percent = %s
        WHERE id = %s
    """
    params = (
        data.get("active"),
        data.get("condition_type"),
        data.get("item_no"),
        data.get("customer"),
        data.get("customer_grp"),
        data.get("customer_hierarchy"),
        data.get("distribution_channel_code"),
        data.get("location_code"),
        data.get("priority"),
        data.get("currency"),
        data.get("sales_price"),
        data.get("uom"),
        data.get("minimum_quantity"),
        data.get("starting_date"),
        data.get("ending_date"),
        data.get("lower_limit"),
        data.get("upper_limit"),
        data.get("transportation_zone_code"),
        data.get("map"),
        data.get("change_type"),
        data.get("updated_from_sap"),
        data.get("sales_division_code"),
        data.get("offer_article"),
        data.get("price_with_tax"),
        data.get("tax_percent"),
        discount_id
    )
    return sql_query, params
 
def check_discount_exists(discount_id):
    sql_query = """
        SELECT id
        FROM DISCOUNT_TABLE
        WHERE id = %s
    """
    params = (discount_id,)
    return sql_query, params

DISCOUNT_FILTER_COLUMNS = {
    "condition_type": "condition_type",
    "item_no": "item_no",
    "customer": "customer",
    "customer_grp": "customer_grp",
    "customer_hierarchy": "customer_hierarchy",
    "distribution_channel_code": "distribution_channel_code",
    "location_code": "location_code",
    "priority": "priority",
    "currency": "currency",
    "sales_price": "sales_price",
    "uom": "uom",
    "minimum_quantity": "minimum_quantity",
    "lower_limit": "lower_limit",
    "upper_limit": "upper_limit",
    "transportation_zone_code": "transportation_zone_code",
    "map": "map",
    "change_type": "change_type",
    "sales_division_code": "sales_division_code",
    "offer_article": "offer_article",
}

def _as_list(value):
    """Turn a single value, a comma-separated string, or a list into a list of strings."""
    if value is None:
        return []
    if isinstance(value, str):
        value = value.split(",")
    elif not isinstance(value, (list, tuple)):
        value = [value]
    return [
        str(v).strip()
        for v in value
        if v is not None and str(v).strip() != ""
    ]

def filter_discounts(data):
    # Accept flat keys ({"item_no": ...}) or nested ({"filters": {"item_no": ...}})
    filters = dict(data)
    nested = filters.pop("filters", None) or {}
    if not isinstance(nested, dict):
        raise ValueError("'filters' must be an object")
    filters.update(nested)

    sql_query = "SELECT * FROM DISCOUNT_TABLE WHERE TRUE"
    params = []

    # Active dropdown ("All" adds nothing)
    sql_query += active_clause(filters.get("active"))

    for key, column in DISCOUNT_FILTER_COLUMNS.items():
        values = _as_list(filters.get(key))
        if not values:
            continue
        if len(values) == 1:
            sql_query += f" AND {column} = %s"
            params.append(values[0])
        else:
            placeholders = ", ".join(["%s"] * len(values))
            sql_query += f" AND {column} IN ({placeholders})"
            params.extend(values)

    # Dates: start on or after, end on or before (same as filter_prices)
    if filters.get("starting_date"):
        sql_query += " AND starting_date >= %s"
        params.append(filters["starting_date"])
    if filters.get("ending_date"):
        sql_query += " AND ending_date <= %s"
        params.append(filters["ending_date"])

    sql_query += " ORDER BY item_no"
    return sql_query, tuple(params)

def deactive_exp_discount_items():
    sql_query = """
        update DISCOUNT_TABLE set active = false where ending_date < %s
    """
    return sql_query

def get_item_discount_details():
    sql_query = """
        select * from DISCOUNT_TABLE where priority = %s
    """
    return 

# remove _first_value depenedency
def _first_value(data, keys):
    for key in keys:
        value = data.get(key)
        if value is not None and str(value).strip() != "":
            return value
    return None

def deactivate_combination_query(data,combination):
    """
    Deactivate every active row with the same combination as `data`.
    <=> is MariaDB's NULL-safe equals, so an empty customer (NULL)
    matches another empty customer instead of never matching.
    """
    where = " AND ".join(f"{column} <=> %s" for column in combination)

    sql_query = f"""
        UPDATE PRICING_TABLE
        SET active = 0
        WHERE active = 1
          AND {where}
    """

    params = tuple(
        _first_value(data, keys) for keys in combination.values()
    )

    return sql_query, params

def deactivate_out_of_window_query():
    """Active records expired before today, or starting after today -> inactive.
    Params: (today_start, tomorrow_start)"""
    return f"""
        UPDATE PRICING_TABLE
        SET `active` = 0
        WHERE `active` = 1
          AND (`ending_date` < %s OR `starting_date` >= %s)
    """

def reactivate_valid_combination_query(combination):
    """Per combination, activate the latest-uploaded record valid today.
    Params: (tomorrow_start, today_start)"""
    partition_cols = ", ".join(f"`{c}`" for c in combination)
    return f"""
        UPDATE PRICING_TABLE p
        JOIN (
            SELECT `id` AS pk,
                   ROW_NUMBER() OVER (
                       PARTITION BY {partition_cols}
                       ORDER BY `id` DESC
                   ) AS rn
            FROM PRICING_TABLE
            WHERE `starting_date` < %s
              AND `ending_date`  >= %s
        ) r ON r.pk = p.`id`
        SET p.`active` = IF(r.rn = 1, 1, 0)
    """

def next_boundary_query():
    """Earliest future moment a price starts or expires. Params: (now, now)"""
    return f"""
        SELECT MIN(t) AS next_at FROM (
            SELECT MIN(`starting_date`) AS t
            FROM PRICING_TABLE
            WHERE `starting_date` > %s
            UNION ALL
            SELECT MIN(`ending_date`) + INTERVAL 1 SECOND AS t
            FROM PRICING_TABLE
            WHERE `ending_date` >= %s
        ) b
    """

def future_boundaries_query():
    """All upcoming start/end moments (capped at ~1 year). Params: (now, now, now, now)"""
    return f"""
        SELECT DISTINCT `starting_date` AS t
        FROM PRICING_TABLE
        WHERE `starting_date` > %s
          AND `starting_date` < %s + INTERVAL 400 DAY
        UNION
        SELECT DISTINCT `ending_date` + INTERVAL 1 SECOND AS t
        FROM PRICING_TABLE
        WHERE `ending_date` >= %s
          AND `ending_date` < %s + INTERVAL 400 DAY
    """

def price_fingerprint_query():
    return f"""
        SELECT MAX(`id`) AS max_id,
               MAX(`updated`) AS max_updated,
               COUNT(*) AS total
        FROM PRICING_TABLE
    """

def get_replicated_version(site_code):
    sql_query = """
        SELECT version_id
        FROM replication_version
        WHERE site_code = %s
        LIMIT 1
    """
    return sql_query, (site_code,)

def get_ho_version_count_data(version_id, site_code):
    sql_qry = """
        SELECT
            COUNT(*) AS version_count
        FROM PRICING_TABLE 
        WHERE version_id = %s
        AND active = 1 
        AND (location_code = %s
        OR location_code IS NULL)
        ORDER BY version_id
    """
    params = (version_id, site_code)

    return sql_qry, params

def get_data_replication(version_id, site_code):
    sql_qry = """
        SELECT
            pt.version_id,
            COUNT(*) OVER (PARTITION BY pt.version_id) AS version_count
        FROM PRICING_TABLE pt
        WHERE pt.version_id > %s
          AND pt.location_code = %s
          OR pt.location_code IS NULL
        ORDER BY pt.version_id
    """
    params = (version_id, site_code)

    return sql_qry, params

def insert_site_settings(data):
    sql_qry = """
    insert into pricing_setting_site (
        site_location,
        site_ip,
        active
    )
    values (
        %s, %s, %s
    )
    """
    params = (
        data['location'],
        data['ip'],
        data['active']
    )

    return sql_qry, params

def select_all_sites():
    sql_qry = """
        SELECT
            id,
            site_location,
            site_ip,
            active,
            created,
            updated
        FROM pricing_setting_site
    """
    return sql_qry

def delete_site_qry(site_id):
    sql_qry = """
    delete from pricing_setting_site
    where id = %s
    """

    params = (
        site_id,
    )

    return sql_qry, params

def update_site_qry(site_id, data):
    sql_qry = """
        UPDATE pricing_setting_site
        SET
            site_location = %s,
            site_ip = %s,
            active = %s
        WHERE id = %s
    """

    params = (
        data["location"],
        data["ip"],
        data["active"],
        site_id
    )

    return sql_qry, params

def _price_query(key_columns):
    where = "".join(
        f" AND {FIELD_MAP[col]} = %s"
        for col in key_columns
    )
    sql_qry = f"""
        SELECT
            id,
            active,
            condition_type,
            item_no,
            customer,
            customer_grp,
            customer_hierarchy,
            distribution_channel_code,
            location_code,
            priority,
            currency,
            sales_price,
            uom,
            minimum_quantity,
            starting_date,
            ending_date,
            lower_limit,
            upper_limit,
            transportation_zone_code,
            map,
            change_type,
            updated_from_sap,
            sales_division_code,
            offer_article,
            price_with_tax,
            tax_percent,
            version_id,
            created,
            updated,
            sales_organization_code
        FROM PRICING_TABLE
        WHERE active = 1
          AND priority = %s
          AND item_no = %s
          AND uom = %s
          AND COALESCE(minimum_quantity, 0) <= %s
          AND ending_date >= NOW()
          {where}
        ORDER BY
            (starting_date <= NOW()) DESC,
            minimum_quantity DESC,
            starting_date DESC
        LIMIT 1
    """
    return sql_qry


ALLOWED_FIELDS = {
    "active", "condition_type", "item_no", "customer", "customer_grp",
    "customer_hierarchy", "distribution_channel_code", "location_code",
    "priority", "currency", "sales_price", "uom", "minimum_quantity",
    "starting_date", "ending_date", "lower_limit", "upper_limit",
    "transportation_zone_code", "map", "change_type", "updated_from_sap",
    "sales_division_code", "offer_article", "price_with_tax", "tax_percent","version_id"
}
#discount

def update_discount(discount_id, update_data):
    fields = {k: v for k, v in update_data.items() if k in ALLOWED_FIELDS}
    set_clause = ", ".join(f"{k} = %s" for k in fields)
    sql = f"UPDATE DISCOUNT_TABLE SET {set_clause} WHERE id = %s"
    params = list(fields.values()) + [discount_id]
    return sql, params

def get_latest_discount_version_id_query():
    return """
        SELECT id AS version_id
        FROM DISCOUNT_VERSION
        ORDER BY id DESC
        LIMIT 1
    """

def insert_discount_version_query(data):
    sql_query = """
        INSERT INTO DISCOUNT_VERSION (
            id,
            file_name,
            record_count,
            uploaded_by
        )
        VALUES (%s, %s, %s, %s)
    """
    params = (
        data.get("id"),
        data.get("file_name"),
        data.get("record_count", 0),
        data.get("uploaded_by"),
    )
    return sql_query, params

def deactivate_discount_combination_query(data, combination):
    """
    Deactivate every active discount with the same combination as `data`.
    A blank value matches both NULL and '' in the table.
    """
    values = [_first_value(data, keys) for keys in combination.values()]
    where, params = discount_combination_where(combination, values)

    sql_query = f"""
        UPDATE DISCOUNT_TABLE
        SET active = 0
        WHERE active = 1
          AND {where}
    """

    return sql_query, params

def discount_combination_where(combination, values):
    """
    WHERE fragment matching a combination, treating NULL and '' as the same "blank".
    CAST(... AS CHAR) keeps a numeric 0 from being equal to ''.
    """
    parts, params = [], []
    for column, value in zip(combination, values):
        if value is None or str(value).strip() == "":
            parts.append(f"(`{column}` IS NULL OR CAST(`{column}` AS CHAR) = '')")
        else:
            parts.append(f"`{column}` = %s")
            params.append(value)
    return " AND ".join(parts), tuple(params)

def get_active_discount_changes_query(last_updated, last_id, site_code, limit):
    """Active discounts for this site changed after the checkpoint (updated, id)."""
    return """
        SELECT *
        FROM DISCOUNT_TABLE
        WHERE active = 1
          AND (updated > %s OR (updated = %s AND id > %s))
          AND (location_code = %s OR location_code IS NULL OR location_code = '')
        ORDER BY updated, id
        LIMIT %s
    """, (last_updated, last_updated, last_id, str(site_code or ""), limit)

def select_all_prices_scheduler():
    return """
        SELECT
            id,
            active,
            condition_type,
            item_no,
            customer,
            customer_grp,
            customer_hierarchy,
            distribution_channel_code,
            location_code,
            priority,
            currency,
            sales_price,
            uom,
            minimum_quantity,
            starting_date,
            ending_date,
            lower_limit,
            upper_limit,
            transportation_zone_code,
            map,
            change_type,
            updated_from_sap,
            sales_division_code,
            offer_article,
            price_with_tax,
            tax_percent,
            version_id,
            created,
            updated,
            sales_organization_code
        FROM PRICING_TABLE
    """

def select_one_sites(site):
    sql_qry = """
        SELECT
            id,
            site_location,
            site_ip,
            active,
            created,
            updated
        FROM pricing_setting_site
        WHERE site_location = %s
    """
    params = (
        site
    )

    return sql_qry, params

def site_permission(location_code, status):
    placeholders = ', '.join(['%s'] * len(location_code))

    sql_qry = f"""
        UPDATE pricing_setting_site
        SET active = %s
        WHERE site_location IN ({placeholders})
    """

    params = (status, *location_code)

    return sql_qry, params

def get_expired_log_message_query(filter_date):
    sql_qry = """
    SELECT
        id,
        custom_message,
        response_message,
        source,
        type,
        ipaddress,
        site_details,
        message_code,
        log_status,
        info,
        error,
        created_at
    FROM log_message
    where created_at < %s
    """

    params = (
        filter_date,
    )
    return sql_qry, params

def insert_expired_log_message_query(expired_logs):
    sql_query = """
        INSERT INTO expired_log_message (
            custom_message,
            response_message,
            source,
            `type`,
            ipaddress,
            site_details,
            message_code,
            log_status,
            info,
            error
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    params = expired_logs

    return sql_query, params

def remove_exp_logs_query(filter_date):
    sql_qry = """
    Delete from log_message
    where created_at < %s
    """
    params = (filter_date,)

    return sql_qry, params

def select_expired_log_message(page, limit):
    offset = (page - 1) * limit
    sql_query = """
        SELECT
            id,
            custom_message,
            response_message,
            source,
            type,
            ipaddress,
            site_details,
            message_code,
            log_status,
            info,
            error,
            created_at
        FROM expired_log_message
        ORDER BY created_at DESC
        LIMIT %s OFFSET %s
    """

    return sql_query, (limit, offset)

def permanently_remove_exp_logs_query(filter_date):
    sql_qry = """
    Delete from expired_log_message
    where created_at < %s
    """
    params = (filter_date, )
    return sql_qry, params

def get_expired_price_query(filter_date):
    sql_query = """
        SELECT
            id,
            active,
            condition_type,
            item_no,
            customer,
            customer_grp,
            customer_hierarchy,
            distribution_channel_code,
            location_code,
            priority,
            currency,
            sales_price,
            uom,
            minimum_quantity,
            starting_date,
            ending_date,
            lower_limit,
            upper_limit,
            transportation_zone_code,
            map,
            change_type,
            updated_from_sap,
            sales_division_code,
            offer_article,
            price_with_tax,
            tax_percent,
            version_id,
            created,
            updated,
            sales_organization_code
        FROM PRICING_TABLE
        WHERE ending_date < %s
    """

    return (
        sql_query,
        (filter_date,)
    )

def insert_expired_price_query(expired_price_logs):
    sql_query = """
        INSERT INTO EXPIRED_PRICING_TABLE (
            active,
            condition_type,
            item_no,
            customer,
            customer_grp,
            customer_hierarchy,
            distribution_channel_code,
            location_code,
            priority,
            currency,
            sales_price,
            uom,
            minimum_quantity,
            starting_date,
            ending_date,
            lower_limit,
            upper_limit,
            transportation_zone_code,
            `map`,
            change_type,
            updated_from_sap,
            sales_division_code,
            offer_article,
            price_with_tax,
            tax_percent,
            version_id,
            sales_organization_code
        )
        VALUES (
            %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s, %s
        )
    """

    params = expired_price_logs

    return sql_query, params

def remove_exp_price_item_query(filter_date):
    sql_qry = """
    Delete from PRICING_TABLE
    where ending_date < %s
    """
    params = (filter_date,)

    return sql_qry, params

def permanently_remove_exp_price_query(filter_date):
    sql_qry = """
    Delete from EXPIRED_PRICING_TABLE
    where created < %s
    """
    params = (filter_date, )
    return sql_qry, params

def insert_ho_settings_query(data):
    sql_qry = """
        INSERT INTO pricing_setting (
            ho_url,
            db_port,
            db_user,
            db_password,
            is_central,
            default_currency,
            sales_organization_code
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    params = (
        data['ho_url'],
        data['db_port'],
        data['db_user'],
        data['db_password'],
        data['is_central'],
        data['default_currency'],
        data['sales_organization_code']
    )
    return sql_qry, params

def get_ho_settings_query():
    sql_qry = """
    select 
        id,
        ho_url,
        db_port,
        db_user,
        db_password,
        is_central,
        default_currency,
        sales_organization_code
    from pricing_setting
    """
    return sql_qry

def update_ho_settings_qry(ho_id, data):
    sql_qry = """
        UPDATE pricing_setting
        SET
            ho_url = %s,
            db_port = %s,
            db_user = %s,
            db_password = %s,
            is_central = %s,
            default_currency = %s,
            sales_organization_code = %s
        WHERE id = %s
    """

    params = (
        data.get('ho_url') or None,
        int(data['db_port']) if data.get('db_port') else None,
        data.get('db_user') or None,
        data.get('db_password') or None,
        data.get('is_central', 0),
        data.get('default_currency') or None,
        data.get('sales_organization_code', 0),
        ho_id
    )

    return sql_qry, params



# =========================================================
# HO COLLECTION REPORT (warehouse, schema set by search_path)
# =========================================================
def select_collection_report(filters):
    conditions = ""
    ls_conditions = ""
    params = {}

    if filters.get("from_date"):
        conditions += " AND si.posting_date >= %(from_date)s::date"
        ls_conditions += " AND lnr.posting_date >= %(from_date)s::date"
        params["from_date"] = filters["from_date"]

    if filters.get("to_date"):
        conditions += " AND si.posting_date <= %(to_date)s::date"
        ls_conditions += " AND lnr.posting_date <= %(to_date)s::date"
        params["to_date"] = filters["to_date"]

    if filters.get("sites"):
        conditions += " AND si.custom_site = ANY(%(sites)s)"
        ls_conditions += " AND lnr.site = ANY(%(sites)s)"
        params["sites"] = filters["sites"]

    if filters.get("customers"):
        conditions += " AND si.customer = ANY(%(customers)s)"
        ls_conditions += " AND lnr.customer = ANY(%(customers)s)"
        params["customers"] = filters["customers"]

    if filters.get("sales_orders"):
        conditions += " AND si.custom_sales_order = ANY(%(sales_orders)s)"
        params["sales_orders"] = filters["sales_orders"]

    if filters.get("sales_invoices"):
        conditions += " AND si.name = ANY(%(sales_invoices)s)"
        params["sales_invoices"] = filters["sales_invoices"]

    # LS Nav Returns have no Sales Order / Sales Invoice, so those two
    # filters exclude them.
    if filters.get("sales_orders") or filters.get("sales_invoices"):
        ls_return_branch = ""
    else:
        # Returns issued through LS Nav (not Sales Invoices). Only returns that
        # have a submitted payment entry are included. Amount columns follow the
        # ERP report: the return total is shown as sales, return and net amount.
        ls_return_branch = f"""
        UNION ALL

        (
        SELECT
            lnr.posting_date::date AS date,
            lnr.site AS site,
            lnr.distribution_channel_code AS channel,
            lnr.name AS so_no,
            cust.customer_type AS customer_type_1,
            lnr.customer AS customer_no,
            lnr.customer_name AS customer_name,
            cust.customer_group AS customer_group,
            NULL::text AS document_no,
            lnr.biller AS biller_id,
            lnr.picker AS driver_id,
            lnr.biller AS cashier_id,
            0::numeric AS advance_amount,
            lnr.total_amt_including_vat AS sales_amount,
            lnr.total_amt_including_vat AS sales_return_amount,
            lnr.total_amt_including_vat AS net_sales_amount,
            0::numeric AS pending_amount,
            (
                SELECT string_agg(DISTINCT pe.mode_of_payment, ', ')
                FROM "tabPayment Entry Reference" per
                JOIN "tabPayment Entry" pe
                    ON pe.name = per.parent
                    AND pe.store_code = per.store_code
                    AND pe.docstatus = 1
                WHERE per.reference_doctype = 'LS Nav Return'
                  AND per.reference_name = lnr.name
            ) AS mode_of_payment,
            'Return' AS status,
            lnr.name AS clearing_doc_no,
            NULL::text AS ageing
        FROM "tabLS Nav Return" lnr
        LEFT JOIN "tabCustomer" cust
            ON cust.name = lnr.customer
            AND cust.store_code = lnr.store_code
        WHERE lnr.docstatus = 1
          AND EXISTS (
                SELECT 1
                FROM "tabPayment Entry Reference" per2
                JOIN "tabPayment Entry" pe2
                    ON pe2.name = per2.parent
                    AND pe2.store_code = per2.store_code
                    AND pe2.docstatus = 1
                WHERE per2.reference_doctype = 'LS Nav Return'
                  AND per2.reference_name = lnr.name
          )
          {ls_conditions}
        )
        """

    sql_qry = f"""
    WITH

    -- Payment modes per invoice (payments that reference a Sales Invoice)
    inv_pay AS (
        SELECT
            per.reference_name AS invoice,
            string_agg(DISTINCT pe.mode_of_payment, ', ') AS mode_of_payment
        FROM "tabPayment Entry Reference" per
        JOIN "tabPayment Entry" pe
            ON pe.name = per.parent
            AND pe.store_code = per.store_code
            AND pe.docstatus = 1
        WHERE per.reference_doctype = 'Sales Invoice'
        GROUP BY per.reference_name
    ),

    -- Partial payments / advances: payments whose references are
    -- Sales Order ONLY. A payment that also references a Sales Invoice
    -- is a full payment and is not an advance.
    so_advance AS (
        SELECT
            per.reference_name AS sales_order,
            SUM(per.allocated_amount) AS advance_amount
        FROM "tabPayment Entry Reference" per
        JOIN "tabPayment Entry" pe
            ON pe.name = per.parent
            AND pe.store_code = per.store_code
            AND pe.docstatus = 1
        WHERE per.reference_doctype = 'Sales Order'
          AND NOT EXISTS (
                SELECT 1
                FROM "tabPayment Entry Reference" x
                WHERE x.parent = per.parent
                  AND x.store_code = per.store_code
                  AND x.reference_doctype = 'Sales Invoice'
          )
        GROUP BY per.reference_name
    ),

    -- Returns (credit notes) per original invoice. Totals are negative.
    inv_return AS (
        SELECT
            sir.return_against AS invoice,
            SUM(sir.grand_total) AS return_amount
        FROM "tabSales Invoice" sir
        WHERE sir.is_return = 1
          AND sir.docstatus = 1
        GROUP BY sir.return_against
    )

    (
    SELECT
        si.posting_date AS date,
        si.custom_site AS site,
        si.custom_distribution_channel AS channel,

        CASE
            WHEN si.is_return = 1 THEN si.name
            ELSE si.custom_sales_order
        END AS so_no,

        cust.customer_type AS customer_type_1,
        si.customer AS customer_no,
        si.customer_name AS customer_name,
        cust.customer_group AS customer_group,

        NULL::text AS document_no,

        COALESCE(si.custom_so_owner, si.custom_biller, si.owner) AS biller_id,
        si.custom_billto_driver AS driver_id,
        COALESCE(si.custom_si_cashier, si.owner) AS cashier_id,

        -- Return invoices carry no advance of their own (avoids double counting)
        CASE
            WHEN si.is_return = 1 THEN 0
            ELSE COALESCE(adv.advance_amount, 0)
        END AS advance_amount,

        si.grand_total AS sales_amount,
        COALESCE(r.return_amount, 0) AS sales_return_amount,
        si.grand_total + COALESCE(r.return_amount, 0) AS net_sales_amount,
        GREATEST(COALESCE(si.outstanding_amount, 0), 0) AS pending_amount,

        ip.mode_of_payment AS mode_of_payment,
        si.status AS status,
        si.name AS clearing_doc_no,

        NULL::text AS ageing

    FROM "tabSales Invoice" si

    LEFT JOIN "tabCustomer" cust
        ON cust.name = si.customer
        AND cust.store_code = si.store_code

    LEFT JOIN inv_pay ip
        ON ip.invoice = si.name

    LEFT JOIN so_advance adv
        ON adv.sales_order = si.custom_sales_order

    LEFT JOIN inv_return r
        ON r.invoice = si.name

    WHERE
        si.docstatus = 1
        AND si.custom_sales_order IS NOT NULL
        {conditions}
    )

    {ls_return_branch}

    ORDER BY
        date DESC,
        clearing_doc_no
    """

    return sql_qry, params


def select_driver_report(filters):
    where = []
    ls_where = []
    params = {}

    if filters.get("end_date"):
        where.append("si.posting_date <= %(end_date)s::date")
        ls_where.append("ls.posting_date <= %(end_date)s::date")
        params["end_date"] = filters["end_date"]

    if filters.get("drivers"):
        where.append("si.custom_billto_driver = ANY(%(drivers)s)")
        ls_where.append("ls.custom_billto_driver = ANY(%(drivers)s)")
        params["drivers"] = filters["drivers"]

    if filters.get("sites"):
        where.append("si.custom_site = ANY(%(sites)s)")
        ls_where.append("ls.site = ANY(%(sites)s)")
        params["sites"] = filters["sites"]

    if filters.get("sales_orders"):
        where.append("si.custom_sales_order = ANY(%(sales_orders)s)")
        ls_where.append("1 = 0")  # LS Nav Returns have no Sales Order
        params["sales_orders"] = filters["sales_orders"]

    if filters.get("sales_invoices"):
        where.append("si.name = ANY(%(sales_invoices)s)")
        ls_where.append("ls.name = ANY(%(sales_invoices)s)")
        params["sales_invoices"] = filters["sales_invoices"]

    where_sql = "".join(f" AND {condition}" for condition in where)
    ls_where_sql = "".join(f" AND {condition}" for condition in ls_where)

    sql_qry = f"""
    (
        SELECT
            si.custom_site AS site,
            si.custom_billto_driver AS driver_account,
            si.posting_date AS posting_date,
            si.custom_sales_order AS order_number,
            si.name AS sales_invoice,
            si.customer AS customer,
            si.customer_name AS customer_name,
            COALESCE(per.outstanding_amount, si.grand_total) AS amount,
            si.grand_total AS total_amount
        FROM "tabSales Invoice" si
        LEFT JOIN (
            SELECT DISTINCT ON (reference_name)
                reference_name, outstanding_amount
            FROM "tabPayment Entry Reference"
            WHERE docstatus = 1
              AND reference_doctype = 'Sales Invoice'
            ORDER BY reference_name, modified DESC
        ) per ON per.reference_name = si.name
        WHERE si.docstatus = 1
          AND si.is_return = 0
          AND si.status <> 'Paid'
          AND si.custom_driver_assignment IS NOT NULL
          AND si.custom_distribution_channel <> '16'
          AND COALESCE(per.outstanding_amount, si.grand_total) > 0
          AND NOT EXISTS (
                SELECT 1
                FROM "tabPayment Entry Reference" per2
                JOIN "tabPayment Entry" pe
                  ON pe.name = per2.parent
                 AND pe.store_code = per2.store_code
                 AND pe.docstatus = 1
                WHERE per2.reference_name = si.name
                  AND pe.mode_of_payment IN ('Credit', 'Credit Card'))
          AND NOT EXISTS (
                SELECT 1
                FROM "tabCustomer Mode of Payment" cmp
                WHERE cmp.parent = si.name
                  AND cmp.parenttype = 'Sales Invoice'
                  AND cmp.mode_of_payment IN ('Credit', 'Credit Card'))
          {where_sql}
    )

    UNION ALL

    (
        SELECT
            si.custom_site,
            si.custom_billto_driver,
            si.posting_date,
            si.custom_sales_order,
            si.name,
            si.customer,
            si.customer_name,
            si.grand_total,
            si.grand_total
        FROM "tabSales Invoice" si
        WHERE si.docstatus = 1
          AND si.is_return = 1
          AND si.custom_driver_assignment IS NOT NULL
          AND si.custom_distribution_channel <> '16'
          AND NOT EXISTS (
                SELECT 1
                FROM "tabPayment Entry Reference" per2
                JOIN "tabPayment Entry" pe
                  ON pe.name = per2.parent
                 AND pe.store_code = per2.store_code
                 AND pe.docstatus = 1
                WHERE per2.reference_name = si.name)
          AND NOT EXISTS (
                SELECT 1
                FROM "tabCustomer Mode of Payment" cmp
                WHERE cmp.parent = si.name
                  AND cmp.parenttype = 'Sales Invoice'
                  AND cmp.mode_of_payment IN ('Credit', 'Credit Card'))
          {where_sql}
    )

    UNION ALL

    (
        SELECT
            ls.site,
            ls.custom_billto_driver,
            ls.posting_date::date,
            ''::text,
            ls.name,
            ls.customer,
            ls.customer_name,
            ls.total_amt_including_vat,
            ls.total_amt_including_vat
        FROM "tabLS Nav Return" ls
        WHERE ls.docstatus = 1
          AND ls.driver_assignment IS NOT NULL
          AND ls.distribution_channel_code IN ('03', '12', '14')
          AND NOT EXISTS (
                SELECT 1
                FROM "tabPayment Entry Reference" per2
                JOIN "tabPayment Entry" pe
                  ON pe.name = per2.parent
                 AND pe.store_code = per2.store_code
                 AND pe.docstatus = 1
                WHERE per2.reference_name = ls.name)
          AND NOT EXISTS (
                SELECT 1
                FROM "tabCustomer Mode of Payment" cmp
                WHERE cmp.parent = ls.name
                  AND cmp.parenttype = 'LS Nav Return'
                  AND cmp.mode_of_payment IN ('Credit', 'Credit Card'))
          {ls_where_sql}
    )

    ORDER BY posting_date DESC, sales_invoice
    """

    return sql_qry, params

def select_card_payment_summary(filters):
    si_where = []
    ch02_where = []
    lsnr_where = []
    params = {}

    # ---------------- Sales Invoice ----------------
    if filters.get("sales_invoice"):
        values = split_filter_values(filters["sales_invoice"])
        if values:
            si_where.append("si.name = ANY(%(sales_invoices)s)")
            ch02_where.append("si.name = ANY(%(sales_invoices)s)")
            lsnr_where.append("lsnr.name = ANY(%(sales_invoices)s)")
            params["sales_invoices"] = values

    # ---------------- Sales Order ----------------
    if filters.get("sales_order"):
        values = split_filter_values(filters["sales_order"])
        if values:
            si_where.append("si.custom_sales_order = ANY(%(sales_orders)s)")
            ch02_where.append("si.custom_sales_order = ANY(%(sales_orders)s)")
            lsnr_where.append("1 = 0")  # LS Nav Return has no Sales Order
            params["sales_orders"] = values

    # ---------------- Site ----------------
    if filters.get("site"):
        values = split_filter_values(filters["site"])
        if values:
            si_where.append("si.custom_site = ANY(%(sites)s)")
            ch02_where.append("si.custom_site = ANY(%(sites)s)")
            lsnr_where.append("lsnr.site = ANY(%(sites)s)")
            params["sites"] = values

    # ---------------- Customer ----------------
    if filters.get("customer"):
        values = split_filter_values(filters["customer"])
        if values:
            si_where.append("si.customer = ANY(%(customers)s)")
            ch02_where.append("si.customer = ANY(%(customers)s)")
            lsnr_where.append("lsnr.customer = ANY(%(customers)s)")
            params["customers"] = values

    # ---------------- Dates (Payment Entry posting date) ----------------
    if filters.get("from_date"):
        for w in (si_where, ch02_where, lsnr_where):
            w.append("pe.posting_date >= %(from_date)s::date")
        params["from_date"] = filters["from_date"]

    if filters.get("to_date"):
        for w in (si_where, ch02_where, lsnr_where):
            w.append("pe.posting_date <= %(to_date)s::date")
        params["to_date"] = filters["to_date"]

    # ---------------- Distribution Channel ----------------
    if filters.get("custom_distribution_channel"):
        values = split_filter_values(filters["custom_distribution_channel"])
        if values:
            si_where.append("si.custom_distribution_channel = ANY(%(distribution_channels)s)")
            ch02_where.append("si.custom_distribution_channel = ANY(%(distribution_channels)s)")
            lsnr_where.append("lsnr.distribution_channel_code = ANY(%(distribution_channels)s)")
            params["distribution_channels"] = values

    si_where_sql = "".join(f" AND {c}" for c in si_where)
    ch02_where_sql = "".join(f" AND {c}" for c in ch02_where)
    lsnr_where_sql = "".join(f" AND {c}" for c in lsnr_where)

    sql_query = f"""
    WITH
    sale_in AS (
        SELECT
            si.custom_site AS site,
            COUNT(*) AS payment_count,
            SUM(per.allocated_amount)::numeric AS paid_amount
        FROM "tabPayment Entry" pe
        INNER JOIN "tabPayment Entry Reference" per
            ON per.parent = pe.name
        INNER JOIN "tabSales Invoice" si
            ON si.name = per.reference_name
        WHERE per.reference_doctype = 'Sales Invoice'
            AND si.custom_distribution_channel != '02'
            AND pe.docstatus = 1
            AND pe.mode_of_payment IN ('Card', 'CC Manual', 'Manual Card')
            {si_where_sql}
        GROUP BY si.custom_site
    ),
    channel_02 AS (
        SELECT
            si.custom_site AS site,
            COUNT(*) AS payment_count,
            SUM(
                CASE
                    WHEN si.is_return = 1 THEN si.grand_total
                    ELSE per.allocated_amount
                END
            )::numeric AS paid_amount
        FROM "tabSales Invoice" si
        INNER JOIN "tabPayment Entry Reference" per
            ON per.reference_doctype = 'Sales Order'
            AND per.reference_name = si.custom_sales_order
        INNER JOIN "tabPayment Entry" pe
            ON pe.name = per.parent
        WHERE si.custom_distribution_channel = '02'
            AND si.is_return IN (0, 1)
            AND pe.mode_of_payment IN ('Card', 'CC Manual', 'Manual Card')
            AND pe.docstatus = 1
            {ch02_where_sql}
        GROUP BY si.custom_site
    ),
    nav_return AS (
        SELECT
            lsnr.site AS site,
            COUNT(*) AS payment_count,
            SUM(per.allocated_amount)::numeric AS paid_amount
        FROM "tabPayment Entry" pe
        INNER JOIN "tabPayment Entry Reference" per
            ON per.parent = pe.name
            AND per.reference_doctype = 'LS Nav Return'
        INNER JOIN "tabLS Nav Return" lsnr
            ON lsnr.name = per.reference_name
        WHERE pe.mode_of_payment IN ('Card', 'CC Manual', 'Manual Card')
            AND pe.docstatus = 1
            {lsnr_where_sql}
        GROUP BY lsnr.site
    ),
    combined AS (
        SELECT site, payment_count, paid_amount FROM sale_in
        UNION ALL
        SELECT site, payment_count, paid_amount FROM channel_02
        UNION ALL
        SELECT site, payment_count, paid_amount FROM nav_return
    )

    SELECT
        c.site AS site,
        c.site AS site_name,
        COALESCE(SUM(c.payment_count), 0)::int AS payment_count,
        ROUND(COALESCE(SUM(c.paid_amount), 0), 2)::float AS paid_amount
    FROM combined c
    GROUP BY c.site
    ORDER BY c.site
    """

    return sql_query, params


def select_sales_ho_report(filters):
    where = []
    ls_where = []
    params = {}

    if filters.get("from_date"):
        where.append("si.posting_date >= %(from_date)s::date")
        ls_where.append("ls.posting_date >= %(from_date)s::date")
        params["from_date"] = filters["from_date"]

    if filters.get("to_date"):
        where.append("si.posting_date <= %(to_date)s::date")
        ls_where.append("ls.posting_date <= %(to_date)s::date")
        params["to_date"] = filters["to_date"]

    if filters.get("customers"):
        where.append("si.customer = ANY(%(customers)s)")
        ls_where.append("ls.customer = ANY(%(customers)s)")
        params["customers"] = filters["customers"]

    if filters.get("sites"):
        where.append("si.custom_site = ANY(%(sites)s)")
        ls_where.append("ls.site = ANY(%(sites)s)")
        params["sites"] = filters["sites"]

    if filters.get("channels"):
        where.append("si.custom_distribution_channel = ANY(%(channels)s)")
        ls_where.append("ls.custom_distribution_channel = ANY(%(channels)s)")
        params["channels"] = filters["channels"]

    if filters.get("sales_invoices"):
        where.append("si.name = ANY(%(sales_invoices)s)")
        ls_where.append("ls.name = ANY(%(sales_invoices)s)")
        params["sales_invoices"] = filters["sales_invoices"]

    if filters.get("sales_orders"):
        where.append("si.custom_sales_order = ANY(%(sales_orders)s)")
        ls_where.append("1 = 0")
        params["sales_orders"] = filters["sales_orders"]

    if filters.get("item_categories"):
        where.append(
            """
            EXISTS(
                SELECT 1
                FROM "tabSales Invoice Item" sii
                JOIN "tabItem" i ON i.name = sii.item_code
                WHERE sii.parent = si.name
                    AND i.custom_item_category_code = ANY(%(item_categories)s)
            )
            """
        )
        ls_where.append(
            """
            EXISTS (
                SELECT 1
                FROM "tabLS Return Items" lsi
                JOIN "tabItem" i on i.name = lsi.item_code
                WHERE lsi.parent = ls.name
                    AND i.custom_item_category_code = ANY(%(item_categories)s)
            )
            """
        )
        params["item_categories"] = filters["item_categories"]

    if filters.get("payment_method") == "Credit":
        where.append("cs.parent IS NOT NULL")
        ls_where.append("cl.parent IS NOT NULL")
    elif filters.get("payment_method") == "Cash":
        where.append("cs.parent IS NULL")
        ls_where.append("cl.parent IS NULL")

    where_sql = "".join(f" AND {condition}" for condition in where)
    ls_where_sql = "".join(f" AND {condition}" for condition in ls_where)

    sql_query = f"""
    WITH 
    credit_si AS (
        SELECT DISTINCT parent
        FROM "tabCustomer Mode of Payment"
        WHERE parenttype = 'Sales Invoice'
            AND mode_of_payment = 'Credit'
    ),
    credit_ls AS (
        SELECT DISTINCT parent
        FROM "tabCustomer Mode of Payment"
        WHERE parenttype = 'LS Nav Return'
            AND mode_of_payment = 'Credit'
    ),
    first_cmop AS (
        SELECT DISTINCT ON (parent) parent, mode_of_payment
        FROM "tabCustomer Mode of Payment"
        WHERE parenttype = 'Sales Invoice'
            AND parentfield = 'custom_mode_of_payment_'
        ORDER BY parent, idx
    ),
    first_pe AS (
        SELECT DISTINCT ON (per.reference_name)
            per.reference_name AS invoice,
            pe.mode_of_payment
        FROM "tabPayment Entry Reference" per
        JOIN "tabPayment Entry" pe
            ON pe.name = per.parent
            AND pe.store_code = per.store_code
            AND pe.docstatus = 1
        WHERE per.reference_doctype = 'Sales Invoice'
        ORDER BY per.reference_name, pe.creation
    )

    (
        SELECT 
            si.name AS sales_invoice,
            CASE
                WHEN cs.parent IS NOT NULL THEN 'Credit'
                ELSE COALESCE(fp.mode_of_payment, 'Cash')
            END AS cp,
            si.custom_site AS site,
            si.custom_distribution_channel AS distribution_channel,
            si.posting_date AS billing_date,
            si.customer AS customer_id,
            si.customer_name AS customer_name,
            si.custom_sales_order AS sales_order,
            si.total AS net_amount,
            si.total_taxes_and_charges AS vat_amount,
            si.grand_total AS total_amount,
            si.custom_vehicle_id AS vehicle,
            fc.mode_of_payment AS payment_method
        FROM "tabSales Invoice" si
        LEFT JOIN credit_si cs ON cs.parent = si.name
        LEFT JOIN first_cmop fc ON fc.parent = si.name
        LEFT JOIN first_pe fp ON fp.invoice = si.name
        WHERE si.docstatus = 1
            {where_sql}
    )

    UNION ALL

    (
        SELECT 
            ls.name,
            CASE WHEN cl.parent IS NOT NULL THEN 'Credit' ELSE 'Cash' END,
            ls.site,
            ls.distribution_channel_code,
            ls.posting_date::date,
            ls.customer,
            ls.customer_name,
            ''::text,
            ls.total_amount,
            ls.total_amt_including_vat - ls.total_amount,
            ls.total_amt_including_vat,
            ls.custom_vehicle_id,
            CASE WHEN cl.parent IS NOT NULL THEN 'Credit' ELSE 'Cash' END
        FROM "tabLS Nav Return" ls
        LEFT JOIN credit_ls cl ON cl.parent = ls.name
        WHERE ls.docstatus = 1
            {ls_where_sql}
    )

    ORDER BY billing_date DESC, sales_invoice
    """

    return sql_query, params


def select_sales_summary_ho_report(filters):
    where = []
    ls_where = []
    params = {}

    if filters.get("from_date"):
        where.append("si.posting_date >= %(from_date)s::date")
        ls_where.append("ls.posting_date >= %(from_date)s::date")
        params["from_date"] = filters["from_date"]

    if filters.get("to_date"):
        where.append("si.posting_date <= %(to_date)s::date")
        ls_where.append("ls.posting_date <= %(to_date)s::date")
        params["to_date"] = filters["to_date"]

    if filters.get("sites"):
        where.append("si.custom_site = ANY(%(sites)s)")
        ls_where.append("ls.site = ANY(%(sites)s)")
        params["sites"] = filters["sites"]

    where_sql = "".join(f" AND {condition}" for condition in where)
    ls_where_sql = "".join(f" AND {condition}" for condition in ls_where)

    # Sales Invoices (returns are already negative) + LS Nav Returns
    # (VAT negated, as in the ERP report), summed per site.
    sql_query = f"""
    SELECT
        t.site,
        ROUND(SUM(t.amount)::numeric, 2) AS amount,
        ROUND(SUM(t.vat_amount)::numeric, 2) AS vat_amount,
        ROUND(SUM(t.total_amount)::numeric, 2) AS total_amount
    FROM (
        SELECT
            si.custom_site AS site,
            COALESCE(si.total, 0) AS amount,
            COALESCE(si.total_taxes_and_charges, 0) AS vat_amount,
            COALESCE(si.grand_total, 0) AS total_amount
        FROM "tabSales Invoice" si
        WHERE si.docstatus = 1
            {where_sql}

        UNION ALL

        SELECT
            ls.site,
            COALESCE(ls.total_amount, 0),
            -COALESCE(ls.total_vat, 0),
            COALESCE(ls.total_amt_including_vat, 0)
        FROM "tabLS Nav Return" ls
        WHERE ls.docstatus = 1
            {ls_where_sql}
    ) t
    GROUP BY t.site
    ORDER BY t.site
    """
    return sql_query, params


def select_customer_article_ho_report(filters):
    where = []
    ls_where = []
    params = {}

    if filters.get("sales_invoices"):
        where.append("si.name = ANY(%(sales_invoices)s)")
        ls_where.append("ls.name = ANY(%(sales_invoices)s)")
        params["sales_invoices"] = filters["sales_invoices"]

    if filters.get("item_codes"):
        where.append("sii.item_code = ANY(%(item_codes)s)")
        ls_where.append("lsi.item_code = ANY(%(item_codes)s)")
        params["item_codes"] = filters["item_codes"]

    if filters.get("customers"):
        where.append("si.customer = ANY(%(customers)s)")
        ls_where.append("ls.customer = ANY(%(customers)s)")
        params["customers"] = filters["customers"]

    if filters.get("posting_dates"):
        where.append("si.posting_date = ANY(%(posting_dates)s::date[])")
        ls_where.append("ls.posting_date = ANY(%(posting_dates)s::date[])")
        params["posting_dates"] = filters["posting_dates"]

    if filters.get("channels"):
        where.append("si.custom_distribution_channel = ANY(%(channels)s)")
        ls_where.append("ls.distribution_channel_code = ANY(%(channels)s)")
        params["channels"] = filters["channels"]

    if filters.get("owners"):
        where.append("si.owner ILIKE ANY(%(owner_patterns)s)")
        ls_where.append("ls.owner ILIKE ANY(%(owner_patterns)s)")
        params["owner_patterns"] = [f"%{v}%" for v in filters["owners"]]

    if filters.get("item_names"):
        where.append("sii.item_name ILIKE ANY(%(item_name_patterns)s)")
        ls_where.append("lsi.item_name ILIKE ANY(%(item_name_patterns)s)")
        params["item_name_patterns"] = [f"%{v}%" for v in filters["item_names"]]

    if filters.get("uoms"):
        where.append("sii.uom = ANY(%(uoms)s)")
        ls_where.append("lsi.uom = ANY(%(uoms)s)")
        params["uoms"] = filters["uoms"]

    if filters.get("sites"):
        where.append("si.custom_site = ANY(%(sites)s)")
        ls_where.append("ls.site = ANY(%(sites)s)")
        params["sites"] = filters["sites"]

    where_sql = "".join(f" AND {c}" for c in where)
    ls_where_sql = "".join(f" AND {c}" for c in ls_where)

    sql_query = f"""
    (
        SELECT
            si.name AS sales_invoice,
            sii.item_code AS item_code,
            sii.item_name AS item_name,
            ROUND(sii.qty::numeric, 2) AS qty,
            sii.uom AS uom,
            si.custom_distribution_channel AS dist_channel,
            si.custom_document_date_ AS custom_document_date_,
            ROUND(sii.rate::numeric, 2) AS rate,
            ROUND(sii.custom_amount_including_vat::numeric, 2) AS gross_amount,
            ROUND(sii.custom_discount::numeric, 2) AS discount_amount,
            ROUND(sii.net_amount::numeric, 2) AS net_amount,
            si.owner AS owner,
            si.custom_site AS site
        FROM "tabSales Invoice Item" sii
        JOIN "tabSales Invoice" si
            ON si.name = sii.parent
            AND si.store_code = sii.store_code
        WHERE si.docstatus = 1
            AND si.is_return = 0
            AND COALESCE(sii.is_free_item, 0) = 0
            {where_sql}
    )

    UNION ALL

    (
        SELECT
            ls.name,
            lsi.item_code,
            lsi.item_name,
            ROUND(lsi.qty::numeric, 2),
            lsi.uom,
            ls.distribution_channel_code,
            ls.posting_date,
            ROUND(lsi.rate::numeric, 2),
            ROUND(lsi.amount_include_vat::numeric, 2),
            0.00::numeric,
            ROUND(lsi.amount::numeric, 2),
            ls.owner,
            ls.site
        FROM "tabLS Return Items" lsi
        JOIN "tabLS Nav Return" ls
            ON ls.name = lsi.parent
            AND ls.store_code = lsi.store_code
        WHERE ls.docstatus = 1
            {ls_where_sql}
    )

    ORDER BY custom_document_date_ DESC NULLS LAST, sales_invoice
    """
    return sql_query, params

def select_stock_variation_report(filters):
    """
    SAP closing qty vs daywise stock qty, up to a given report date.
    Returns every unresolved difference: days since the item/plant last matched
    (all days with a difference if it never matched), up to posting_date.

    filters:
        posting_date : 'YYYY-MM-DD'  (required) - report date, applied as sap.postingdate <= posting_date
        warehouses   : list[str]     (optional) - plant filter
        item_codes   : list[str]     (optional)
    """
    conditions = ""
    params = {"posting_date": filters.get("posting_date")}

    if filters.get("warehouses"):
        conditions += " AND sap.plant = ANY(%(warehouses)s)"
        params["warehouses"] = filters["warehouses"]

    if filters.get("item_codes"):
        conditions += " AND sap.itemcode = ANY(%(item_codes)s)"
        params["item_codes"] = filters["item_codes"]

    sql_qry = f"""
    WITH compare AS (
        SELECT
            sap.postingdate,
            sap.plant,
            sap.itemcode,
            sap.itemname,
            sap.uom,
            sap.closeqty,
            store.qty_after_transaction,
            (sap.closeqty IS DISTINCT FROM store.qty_after_transaction) AS has_diff
        FROM staging."tabReserved Bin__SAP" sap
        JOIN staging."tbl_daywise_stock" store
            ON store.item_code = sap.itemcode
           AND sap.plant = store.site_code::text
           AND store.posting_datetime::date = sap.postingdate
        WHERE sap.postingdate <= %(posting_date)s::date
        {conditions}
    ),
    last_clear AS (
        SELECT
            itemcode,
            plant,
            MAX(postingdate) AS cleared_on
        FROM compare
        WHERE has_diff = false
        GROUP BY itemcode, plant
    )
    SELECT
        c.postingdate,
        c.plant,
        c.itemcode,
        c.itemname,
        c.uom,
        c.closeqty,
        c.qty_after_transaction
    FROM compare c
    LEFT JOIN last_clear lc
        ON lc.itemcode = c.itemcode
       AND lc.plant = c.plant
    WHERE c.has_diff
      AND (lc.cleared_on IS NULL OR c.postingdate > lc.cleared_on)
    ORDER BY c.itemcode, c.plant, c.postingdate
    """
    # sql_qry = f"""
    #     SELECT
    #     postingdate,
    #     sap.plant,
    #     itemcode,
    #     itemname,
    #     uom,
    #     closeqty,
    #     store.qty_after_transaction
    # FROM staging."tabReserved Bin__SAP" sap
    # JOIN staging."tbl_daywise_stock" store
    #     ON store.item_code = sap.itemcode
    # WHERE sap.postingdate = %(posting_date)s
    #   AND sap.plant = store.plant::text
    #   AND store.posting_datetime::date = %(posting_date)s
    #   AND (
    #         sap.closeqty != store.qty_after_transaction
    #      OR EXISTS (
    #             SELECT 1
    #             FROM staging."tabReserved Bin__SAP" prev_sap
    #             JOIN staging."tbl_daywise_stock" prev_store
    #                 ON prev_store.item_code = prev_sap.itemcode
    #                AND prev_store.site_code::text = prev_sap.plant
    #                AND prev_store.posting_datetime::date = prev_sap.postingdate
    #             WHERE prev_sap.itemcode = sap.itemcode
    #               AND prev_sap.plant = sap.plant
    #               AND prev_sap.postingdate < %(posting_date)s
    #               AND prev_sap.closeqty != prev_store.qty_after_transaction
    #         )
    #   )
    # {conditions}
    #     """
    

    return sql_qry, params


# ---------------------------------------------------------------------------
# HO Dashboard (warehouse `staging` schema, read-only).
# Common params: start, end (dates); customers / items (list[str] or NULL = no filter).
# Invoice / payment amounts are split across an invoice's items by item value,
# so the Item filter never double counts.
# ---------------------------------------------------------------------------
_DASHBOARD_CUSTOMER_FILTER = (
    "(%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))"
    " AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))"
    " AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))"
    " AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))"
    " AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))"
)
_DASHBOARD_ITEM_EXISTS_FILTER = """(%(items)s::text[] IS NULL OR EXISTS (
        SELECT 1 FROM staging."tabSales Invoice Item" sii
        WHERE sii.parent = si.name AND rtrim(sii.item_name) = ANY(%(items)s)))"""


def _rows(sql: str, params: dict) -> list:
    with get_connection() as conn:
        return conn.execute(sql, params).fetchall()


def _scalar(sql: str, params: dict):
    rows = _rows(sql, params)
    return list(rows[0].values())[0] if rows else None


def _num(v) -> float:
    return round(float(v or 0), 2)


# ---------------------------------------------------------------- KPIs
DASHBOARD_INVOICES_SQL = f"""
SELECT COUNT(DISTINCT si.name)
FROM staging."tabSales Invoice" si
WHERE si.docstatus = 1
  AND si.posting_date BETWEEN %(start)s AND %(end)s
  AND {_DASHBOARD_CUSTOMER_FILTER} AND {_DASHBOARD_ITEM_EXISTS_FILTER}
"""

DASHBOARD_RETURNS_SQL = f"""
SELECT COUNT(DISTINCT si.name)
FROM staging."tabSales Invoice" si
WHERE si.docstatus = 1 AND si.is_return = 1
  AND si.posting_date BETWEEN %(start)s AND %(end)s
  AND {_DASHBOARD_CUSTOMER_FILTER} AND {_DASHBOARD_ITEM_EXISTS_FILTER}
"""

DASHBOARD_PAYMENTS_SQL = """
WITH pe AS (
    SELECT name, rtrim(party_name) AS party_name, total_allocated_amount,
           COALESCE(NULLIF(site_code, ''), NULLIF(custom_so_site, ''),
           CASE left(name, 2) WHEN '12' THEN '2112' WHEN '17' THEN '2117' WHEN '32' THEN '2132' END) AS site
    FROM staging."tabPayment Entry"
    WHERE posting_date BETWEEN %(start)s AND %(end)s
      AND docstatus = 1 AND payment_type = 'Receive'
),
refs AS (
    SELECT per.parent, per.reference_name, SUM(per.allocated_amount) AS alloc
    FROM staging."tabPayment Entry Reference" per
    JOIN pe ON pe.name = per.parent
    WHERE per.reference_doctype = 'Sales Invoice'
    GROUP BY per.parent, per.reference_name
),
inv AS (
    SELECT sii.parent, SUM(sii.amount) AS total_amount, COUNT(*) AS n_items
    FROM staging."tabSales Invoice Item" sii
    WHERE sii.parent IN (SELECT reference_name FROM refs)
    GROUP BY sii.parent
),
split AS (
    SELECT rtrim(si.customer_name) AS customer_name, rtrim(sii.item_name) AS item_name,
           r.alloc * CASE WHEN inv.total_amount <> 0
                          THEN sii.amount / inv.total_amount
                          ELSE 1.0 / inv.n_items END AS amount,
           si.custom_site AS site, si.custom_distribution_channel AS channel,
           rtrim(si.custom_billto_driver) AS driver, split_part(rtrim(si.custom_cashier), '@', 1) AS cashier
    FROM refs r
    JOIN staging."tabSales Invoice" si       ON si.name = r.reference_name
    JOIN staging."tabSales Invoice Item" sii ON sii.parent = r.reference_name
    JOIN inv                                  ON inv.parent = r.reference_name
),
rest AS (
    SELECT pe.name, pe.party_name, pe.site,
           pe.total_allocated_amount - COALESCE(x.alloc, 0) AS amount
    FROM pe
    LEFT JOIN (SELECT parent, SUM(alloc) AS alloc FROM refs GROUP BY parent) x
           ON x.parent = pe.name
),
so_inv AS (
    -- the part of a payment not allocated to an invoice, but linked to a Sales Order:
    -- when exactly one submitted invoice was raised from that order, it belongs to that invoice
    SELECT rest.name AS pe_name, MIN(si.name) AS inv
    FROM rest
    JOIN staging."tabPayment Entry Reference" per
      ON per.parent = rest.name AND per.reference_doctype = 'Sales Order'
    JOIN staging."tabSales Invoice" si
      ON si.custom_sales_order = per.reference_name AND si.docstatus = 1 AND si.is_return = 0
    WHERE abs(rest.amount) > 0.005
    GROUP BY rest.name
    HAVING COUNT(DISTINCT si.name) = 1
),
so_items AS (
    SELECT sii.parent, SUM(sii.amount) AS total_amount, COUNT(*) AS n_items
    FROM staging."tabSales Invoice Item" sii
    WHERE sii.parent IN (SELECT inv FROM so_inv)
    GROUP BY sii.parent
),
rest_split AS (
    SELECT rtrim(si.customer_name) AS customer_name, rtrim(sii.item_name) AS item_name,
           rest.amount * CASE WHEN so_items.total_amount <> 0
                              THEN sii.amount / so_items.total_amount
                              ELSE 1.0 / so_items.n_items END AS amount,
           si.custom_site AS site, si.custom_distribution_channel AS channel,
           rtrim(si.custom_billto_driver) AS driver, split_part(rtrim(si.custom_cashier), '@', 1) AS cashier
    FROM rest
    JOIN so_inv                               ON so_inv.pe_name = rest.name
    JOIN staging."tabSales Invoice" si        ON si.name = so_inv.inv
    JOIN staging."tabSales Invoice Item" sii  ON sii.parent = si.name
    JOIN so_items                             ON so_items.parent = si.name
),
unassigned AS (
    SELECT rest.party_name AS customer_name, NULL::text AS item_name, rest.amount,
           rest.site, NULL::text AS channel, NULL::text AS driver, NULL::text AS cashier
    FROM rest
    WHERE rest.name NOT IN (SELECT pe_name FROM so_inv)
),
rows AS (SELECT * FROM split UNION ALL SELECT * FROM rest_split UNION ALL SELECT * FROM unassigned)
SELECT COALESCE(SUM(amount), 0)
FROM rows
WHERE (%(customers)s::text[] IS NULL OR rtrim(customer_name) = ANY(%(customers)s))
  AND (%(items)s::text[] IS NULL OR rtrim(item_name) = ANY(%(items)s))
  AND (%(sites)s::text[] IS NULL OR site = ANY(%(sites)s))
  AND (%(channels)s::text[] IS NULL OR channel = ANY(%(channels)s))
  AND (%(drivers)s::text[] IS NULL OR driver = ANY(%(drivers)s))
  AND (%(cashiers)s::text[] IS NULL OR cashier = ANY(%(cashiers)s))
"""

DASHBOARD_OUTSTANDING_SQL = """
WITH inv AS (
    SELECT si.name, rtrim(si.customer_name) AS customer_name, si.outstanding_amount AS oa
    FROM staging."tabSales Invoice" si
    WHERE si.docstatus = 1 AND si.is_return = 0 AND si.outstanding_amount > 0
      AND si.posting_date BETWEEN %(start)s AND %(end)s
      AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
      AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
      AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
      AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
),
pay AS (
    SELECT per.reference_name AS inv, SUM(per.allocated_amount) AS alloc
    FROM staging."tabPayment Entry Reference" per
    JOIN staging."tabPayment Entry" pe ON pe.name = per.parent
    WHERE pe.docstatus = 1 AND pe.payment_type = 'Receive'
      AND per.reference_doctype = 'Sales Invoice'
      AND per.reference_name IN (SELECT name FROM inv)
    GROUP BY per.reference_name
),
bal AS (
    SELECT inv.name, inv.customer_name,
           GREATEST(inv.oa - COALESCE(pay.alloc, 0), 0) AS balance
    FROM inv LEFT JOIN pay ON pay.inv = inv.name
),
open_inv AS (SELECT * FROM bal WHERE balance > 0),
items AS (
    SELECT sii.parent, rtrim(sii.item_name) AS item_name, sii.amount,
           SUM(sii.amount) OVER (PARTITION BY sii.parent) AS total_amount,
           COUNT(*)        OVER (PARTITION BY sii.parent) AS n_items
    FROM staging."tabSales Invoice Item" sii
    WHERE sii.parent IN (SELECT name FROM open_inv)
),
rows AS (
    SELECT o.customer_name, i.item_name,
           o.balance * CASE WHEN i.parent IS NULL THEN 1
                            WHEN i.total_amount <> 0 THEN i.amount / i.total_amount
                            ELSE 1.0 / i.n_items END AS amount
    FROM open_inv o LEFT JOIN items i ON i.parent = o.name
)
SELECT COALESCE(SUM(amount), 0)
FROM rows
WHERE (%(customers)s::text[] IS NULL OR rtrim(customer_name) = ANY(%(customers)s))
  AND (%(items)s::text[] IS NULL OR rtrim(item_name) = ANY(%(items)s))
"""


_DASHBOARD_BUCKET_DAY = "to_char(b.posting_date, 'YYYY-MM-DD')"
_DASHBOARD_BUCKET_HOUR = (
    "to_char(b.posting_date, 'YYYY-MM-DD') || ' ' || "
    "lpad(mod((b.posting_time / 3600000000000)::int, 24)::text, 2, '0') || ':00'"
)

_DASHBOARD_SALES_TREND_SQL = """
WITH base AS (
    SELECT si.name, si.posting_date, si.posting_time, si.grand_total
    FROM staging."tabSales Invoice" si
    WHERE si.docstatus = 1
      AND si.posting_date BETWEEN %(start)s AND %(end)s
      AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
      AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
      AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
      AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
      AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
),
lines AS (
    SELECT sii.parent, rtrim(sii.item_name) AS item_name, sii.amount,
           SUM(sii.amount) OVER (PARTITION BY sii.parent) AS tot,
           COUNT(*)        OVER (PARTITION BY sii.parent) AS n
    FROM staging."tabSales Invoice Item" sii JOIN base ON base.name = sii.parent
)
SELECT {bucket} AS bucket,
       SUM(b.grand_total * CASE WHEN l.tot <> 0 THEN l.amount / l.tot ELSE 1.0 / l.n END) AS amount
FROM base b JOIN lines l ON l.parent = b.name
WHERE (%(items)s::text[] IS NULL OR rtrim(l.item_name) = ANY(%(items)s))
GROUP BY 1 ORDER BY 1
"""


def select_dashboard_sales_trend(granularity):
    """Net sales per day ('day') or per hour ('hour'); returns the SQL (bucket is one of two constants)."""
    bucket = _DASHBOARD_BUCKET_HOUR if granularity == "hour" else _DASHBOARD_BUCKET_DAY
    return _DASHBOARD_SALES_TREND_SQL.format(bucket=bucket)


# ---------------------------------------------------------------------------
# HO Dashboard - Returns: submitted return invoices (is_return = 1) per bucket.
# Same item-split as the Net Sales trend, so the Item filter shows that item's own share.
# Return invoices carry negative grand_total; amount is returned as a positive magnitude.
# `invoices` counts distinct return invoices in the bucket (with the Item filter: those containing the item).
# ---------------------------------------------------------------------------
_DASHBOARD_RETURNS_SQL = """
WITH base AS (
    SELECT si.name, si.posting_date, si.posting_time, si.grand_total
    FROM staging."tabSales Invoice" si
    WHERE si.docstatus = 1 AND si.is_return = 1
      AND si.posting_date BETWEEN %(start)s AND %(end)s
      AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
      AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
      AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
      AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
      AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
),
lines AS (
    SELECT sii.parent, rtrim(sii.item_name) AS item_name, sii.amount,
           SUM(sii.amount) OVER (PARTITION BY sii.parent) AS tot,
           COUNT(*)        OVER (PARTITION BY sii.parent) AS n
    FROM staging."tabSales Invoice Item" sii JOIN base ON base.name = sii.parent
)
SELECT {bucket} AS bucket,
       -SUM(b.grand_total * CASE WHEN l.tot <> 0 THEN l.amount / l.tot ELSE 1.0 / l.n END) AS amount,
       COUNT(DISTINCT b.name) AS invoices
FROM base b JOIN lines l ON l.parent = b.name
WHERE (%(items)s::text[] IS NULL OR rtrim(l.item_name) = ANY(%(items)s))
GROUP BY 1 ORDER BY 1
"""


def select_dashboard_returns(granularity):
    """Returned value + return-invoice count per day ('day') or per hour ('hour')."""
    bucket = _DASHBOARD_BUCKET_HOUR if granularity == "hour" else _DASHBOARD_BUCKET_DAY
    return _DASHBOARD_RETURNS_SQL.format(bucket=bucket)


# ---------------------------------------------------------------------------
# HO Dashboard - Top Customers: per customer, over the selected range
#   invoiced    = net sales (returns netted off), same basis as the Net Sales trend
#   collected   = payments received, same basis as the Payments KPI (unallocated part kept on the payer)
#   outstanding = open balance, same basis as the Outstanding KPI
# All three are item-split, so the Item filter shows each item's own share. The collected and
# outstanding queries are the KPI queries with only their final SELECT changed to group by customer,
# so their totals equal the KPI cards.
# ---------------------------------------------------------------------------
_KPI_TAIL = "SELECT COALESCE(SUM(amount), 0)\nFROM rows\nWHERE (%(customers)s::text[] IS NULL OR rtrim(customer_name) = ANY(%(customers)s))\n  AND (%(items)s::text[] IS NULL OR rtrim(item_name) = ANY(%(items)s))\n"
_BY_CUSTOMER_TAIL = "SELECT customer_name, SUM(amount) AS amount\nFROM rows\nWHERE (%(customers)s::text[] IS NULL OR rtrim(customer_name) = ANY(%(customers)s))\n  AND (%(items)s::text[] IS NULL OR rtrim(item_name) = ANY(%(items)s))\nGROUP BY 1\n"
# payment rows also carry the site / channel of their invoice, so their tails filter on those too
_PAY_ROW_FILTER = "  AND (%(sites)s::text[] IS NULL OR site = ANY(%(sites)s))\n  AND (%(channels)s::text[] IS NULL OR channel = ANY(%(channels)s))\n  AND (%(drivers)s::text[] IS NULL OR driver = ANY(%(drivers)s))\n  AND (%(cashiers)s::text[] IS NULL OR cashier = ANY(%(cashiers)s))\n"
_PAY_TAIL = _KPI_TAIL + _PAY_ROW_FILTER
_PAY_BY_CUSTOMER_TAIL = _BY_CUSTOMER_TAIL.replace("GROUP BY 1\n", _PAY_ROW_FILTER + "GROUP BY 1\n")
assert DASHBOARD_PAYMENTS_SQL.endswith(_PAY_TAIL) and DASHBOARD_OUTSTANDING_SQL.endswith(_KPI_TAIL)
DASHBOARD_COLLECTED_BY_CUSTOMER_SQL = DASHBOARD_PAYMENTS_SQL[: -len(_PAY_TAIL)] + _PAY_BY_CUSTOMER_TAIL
DASHBOARD_OUTSTANDING_BY_CUSTOMER_SQL = DASHBOARD_OUTSTANDING_SQL[: -len(_KPI_TAIL)] + _BY_CUSTOMER_TAIL

DASHBOARD_INVOICED_BY_CUSTOMER_SQL = """
WITH base AS (
    SELECT si.name, rtrim(si.customer_name) AS customer_name, si.grand_total
    FROM staging."tabSales Invoice" si
    WHERE si.docstatus = 1
      AND si.posting_date BETWEEN %(start)s AND %(end)s
      AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
      AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
      AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
      AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
      AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
),
lines AS (
    SELECT sii.parent, rtrim(sii.item_name) AS item_name, sii.amount,
           SUM(sii.amount) OVER (PARTITION BY sii.parent) AS tot,
           COUNT(*)        OVER (PARTITION BY sii.parent) AS n
    FROM staging."tabSales Invoice Item" sii JOIN base ON base.name = sii.parent
)
SELECT b.customer_name,
       SUM(b.grand_total * CASE WHEN l.tot <> 0 THEN l.amount / l.tot ELSE 1.0 / l.n END) AS amount
FROM base b JOIN lines l ON l.parent = b.name
WHERE (%(items)s::text[] IS NULL OR rtrim(l.item_name) = ANY(%(items)s))
GROUP BY 1
"""


# ---------------------------------------------------------------------------
# HO Dashboard - Top Items: per item over the selected range
#   amount   = net sales (returns netted off), the item's own share of each invoice, same basis as Net Sales
#   qty      = net quantity as sold (return invoices carry negative quantities)
#   invoices = distinct non-return invoices containing the item
# ---------------------------------------------------------------------------
DASHBOARD_ITEMS_BREAKDOWN_SQL = """
WITH base AS (
    SELECT si.name, si.is_return, si.grand_total
    FROM staging."tabSales Invoice" si
    WHERE si.docstatus = 1
      AND si.posting_date BETWEEN %(start)s AND %(end)s
      AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
      AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
      AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
      AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
      AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
),
lines AS (
    SELECT sii.parent, rtrim(sii.item_name) AS item_name, sii.amount, sii.qty,
           SUM(sii.amount) OVER (PARTITION BY sii.parent) AS tot,
           COUNT(*)        OVER (PARTITION BY sii.parent) AS n
    FROM staging."tabSales Invoice Item" sii JOIN base ON base.name = sii.parent
)
SELECT l.item_name,
       SUM(b.grand_total * CASE WHEN l.tot <> 0 THEN l.amount / l.tot ELSE 1.0 / l.n END) AS amount,
       SUM(l.qty) AS qty,
       COUNT(DISTINCT b.name) FILTER (WHERE b.is_return = 0) AS invoices
FROM base b JOIN lines l ON l.parent = b.name
WHERE l.item_name IS NOT NULL
  AND (%(items)s::text[] IS NULL OR rtrim(l.item_name) = ANY(%(items)s))
GROUP BY 1
"""


# ---------------------------------------------------------------------------
# HO Dashboard - Outstanding Aging: the Outstanding KPI's open balances (same invoices, same item split),
# bucketed by invoice age = days from the invoice posting_date to the END of the selected range.
# Buckets (days): 0-7, 8-14, 15-30, 31-60, 61+. The buckets add up to the Outstanding KPI.
# ---------------------------------------------------------------------------
AGING_BUCKETS = ("0-7", "8-14", "15-30", "31-60", "61+")
_AGING_CASE = """CASE WHEN (%(end)s::date - posting_date) <= 7 THEN '0-7'
            WHEN (%(end)s::date - posting_date) <= 14 THEN '8-14'
            WHEN (%(end)s::date - posting_date) <= 30 THEN '15-30'
            WHEN (%(end)s::date - posting_date) <= 60 THEN '31-60'
            ELSE '61+' END"""


def _aging_sql():
    sql = DASHBOARD_OUTSTANDING_SQL
    for old, new in (
        ("SELECT si.name, rtrim(si.customer_name) AS customer_name, si.outstanding_amount AS oa",
         "SELECT si.name, rtrim(si.customer_name) AS customer_name, si.posting_date, si.outstanding_amount AS oa"),
        ("SELECT inv.name, inv.customer_name,", "SELECT inv.name, inv.customer_name, inv.posting_date,"),
        ("SELECT o.customer_name, i.item_name,", "SELECT o.customer_name, o.posting_date, i.item_name,"),
    ):
        assert sql.count(old) == 1, old
        sql = sql.replace(old, new)
    assert sql.endswith(_KPI_TAIL)
    tail = (
        "SELECT " + _AGING_CASE + " AS bucket, SUM(amount) AS amount\nFROM rows\n"
        "WHERE (%(customers)s::text[] IS NULL OR customer_name = ANY(%(customers)s))\n"
        "  AND (%(items)s::text[] IS NULL OR item_name = ANY(%(items)s))\nGROUP BY 1\n"
    )
    return sql[: -len(_KPI_TAIL)] + tail


DASHBOARD_AGING_SQL = _aging_sql()


def _aging_invoices_sql():
    """The open invoices behind one aging bucket: the aging SQL with the invoice name carried through
    and the final SELECT grouped by invoice, so the rows add up to that bucket's amount."""
    sql = _aging_sql()
    old = "SELECT o.customer_name, o.posting_date, i.item_name,"
    assert sql.count(old) == 1
    sql = sql.replace(old, "SELECT o.name AS invoice, o.customer_name, o.posting_date, i.item_name,")
    head = sql[: sql.rindex("SELECT " + _AGING_CASE)]
    tail = (
        "SELECT r.invoice, r.customer_name, r.posting_date, si.due_date, si.custom_site AS site,\n"
        "       si.custom_distribution_channel AS channel, si.grand_total,\n"
        "       (%(end)s::date - r.posting_date) AS age_days, SUM(r.amount) AS amount\n"
        "FROM rows r JOIN staging.\"tabSales Invoice\" si ON si.name = r.invoice\n"
        "WHERE (%(customers)s::text[] IS NULL OR r.customer_name = ANY(%(customers)s))\n"
        "  AND (%(items)s::text[] IS NULL OR r.item_name = ANY(%(items)s))\n"
        "  AND (" + _AGING_CASE.replace("posting_date", "r.posting_date") + ") = %(bucket)s\n"
        "GROUP BY r.invoice, r.customer_name, r.posting_date, si.due_date, si.custom_site,\n"
        "         si.custom_distribution_channel, si.grand_total\n"
        "HAVING SUM(r.amount) > 0\nORDER BY SUM(r.amount) DESC, r.invoice\n"
    )
    return head + tail


DASHBOARD_AGING_INVOICES_SQL = _aging_invoices_sql()


# ---------------------------------------------------------------------------
# HO Dashboard - Sales by hour of day: net sales (returns netted off, item-split) summed per hour 00-23
# over the selected range. Same basis and filters as the Net Sales trend.
# ---------------------------------------------------------------------------
_DASHBOARD_HOUR_OF_DAY = "lpad(mod((b.posting_time / 3600000000000)::int, 24)::text, 2, '0')"
DASHBOARD_SALES_BY_HOUR_SQL = _DASHBOARD_SALES_TREND_SQL.format(bucket=_DASHBOARD_HOUR_OF_DAY)


# ---------------------------------------------------------------------------
# HO Dashboard - Average Invoice Value: per bucket, net sales (same basis as the Net Sales trend) and the
# number of distinct non-return invoices; average = net sales / invoices. With the Item filter both are that
# item's own share / the invoices containing it.
# ---------------------------------------------------------------------------
_DASHBOARD_INVOICE_VALUE_SQL = """
WITH base AS (
    SELECT si.name, si.is_return, si.posting_date, si.posting_time, si.grand_total
    FROM staging."tabSales Invoice" si
    WHERE si.docstatus = 1
      AND si.posting_date BETWEEN %(start)s AND %(end)s
      AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
      AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
      AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
      AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
      AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
),
lines AS (
    SELECT sii.parent, rtrim(sii.item_name) AS item_name, sii.amount,
           SUM(sii.amount) OVER (PARTITION BY sii.parent) AS tot,
           COUNT(*)        OVER (PARTITION BY sii.parent) AS n
    FROM staging."tabSales Invoice Item" sii JOIN base ON base.name = sii.parent
)
SELECT {bucket} AS bucket,
       SUM(b.grand_total * CASE WHEN l.tot <> 0 THEN l.amount / l.tot ELSE 1.0 / l.n END) AS amount,
       COUNT(DISTINCT b.name) FILTER (WHERE b.is_return = 0) AS invoices
FROM base b JOIN lines l ON l.parent = b.name
WHERE (%(items)s::text[] IS NULL OR l.item_name = ANY(%(items)s))
GROUP BY 1 ORDER BY 1
"""


def select_dashboard_invoice_value(granularity):
    """Net sales + invoice count per day ('day') or hour ('hour')."""
    bucket = _DASHBOARD_BUCKET_HOUR if granularity == "hour" else _DASHBOARD_BUCKET_DAY
    return _DASHBOARD_INVOICE_VALUE_SQL.format(bucket=bucket)


# ---------------------------------------------------------------------------
# HO Dashboard - Active Customers: distinct customers (trailing spaces ignored) with at least one non-return
# invoice per bucket, plus those invoices. With the Item filter: invoices containing the item.
# ---------------------------------------------------------------------------
_DASHBOARD_ACTIVE_CUSTOMERS_SQL = """
WITH base AS (
    SELECT si.name, si.is_return, rtrim(si.customer_name) AS customer_name, si.posting_date, si.posting_time
    FROM staging."tabSales Invoice" si
    WHERE si.docstatus = 1 AND si.is_return = 0
      AND si.posting_date BETWEEN %(start)s AND %(end)s
      AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
      AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
      AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
      AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
      AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
      AND (%(items)s::text[] IS NULL OR EXISTS (
            SELECT 1 FROM staging."tabSales Invoice Item" sii
            WHERE sii.parent = si.name AND rtrim(sii.item_name) = ANY(%(items)s)))
)
SELECT {bucket} AS bucket,
       COUNT(DISTINCT b.customer_name) AS customers,
       COUNT(DISTINCT b.name) AS invoices
FROM base b
GROUP BY 1 ORDER BY 1
"""

_DASHBOARD_ACTIVE_CUSTOMERS_TOTAL_SQL = """
SELECT COUNT(DISTINCT rtrim(si.customer_name)) AS customers
FROM staging."tabSales Invoice" si
WHERE si.docstatus = 1 AND si.is_return = 0
  AND si.posting_date BETWEEN %(start)s AND %(end)s
  AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
      AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
      AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
      AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
      AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
  AND (%(items)s::text[] IS NULL OR EXISTS (
        SELECT 1 FROM staging."tabSales Invoice Item" sii
        WHERE sii.parent = si.name AND rtrim(sii.item_name) = ANY(%(items)s)))
"""
DASHBOARD_ACTIVE_CUSTOMERS_TOTAL_SQL = _DASHBOARD_ACTIVE_CUSTOMERS_TOTAL_SQL


def select_dashboard_active_customers(granularity):
    """Distinct customers + invoices per day ('day') or hour ('hour')."""
    bucket = _DASHBOARD_BUCKET_HOUR if granularity == "hour" else _DASHBOARD_BUCKET_DAY
    return _DASHBOARD_ACTIVE_CUSTOMERS_SQL.format(bucket=bucket)


DASHBOARD_AVAILABLE_DATES_SQL = """
SELECT MIN(posting_date) AS min_date, MAX(posting_date) AS max_date
FROM staging."tabSales Invoice" WHERE docstatus = 1
"""

DASHBOARD_CUSTOMERS_SQL = f"""
SELECT DISTINCT rtrim(si.customer_name) AS customer_name
FROM staging."tabSales Invoice" si
WHERE si.docstatus = 1 AND si.customer_name IS NOT NULL
  AND si.posting_date BETWEEN %(start)s AND %(end)s
  AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
  AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
  AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
  AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
  AND {_DASHBOARD_ITEM_EXISTS_FILTER}
ORDER BY 1
"""

# Dropdown options: sites and distribution channels that have invoices in the range. Each list follows the
# other's selection (picking site 2117 only offers the channels 2117 uses).
DASHBOARD_SITES_SQL = """
SELECT DISTINCT si.custom_site AS value
FROM staging."tabSales Invoice" si
WHERE si.docstatus = 1 AND btrim(COALESCE(si.custom_site, '')) <> ''
  AND si.posting_date BETWEEN %(start)s AND %(end)s
  AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
  AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
  AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
  AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
  AND (%(items)s::text[] IS NULL OR EXISTS (SELECT 1 FROM staging."tabSales Invoice Item" sii
       WHERE sii.parent = si.name AND rtrim(sii.item_name) = ANY(%(items)s)))
ORDER BY 1
"""

DASHBOARD_CHANNELS_SQL = """
SELECT DISTINCT si.custom_distribution_channel AS value
FROM staging."tabSales Invoice" si
WHERE si.docstatus = 1 AND btrim(COALESCE(si.custom_distribution_channel, '')) <> ''
  AND si.posting_date BETWEEN %(start)s AND %(end)s
  AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
  AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
  AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
  AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
  AND (%(items)s::text[] IS NULL OR EXISTS (SELECT 1 FROM staging."tabSales Invoice Item" sii
       WHERE sii.parent = si.name AND rtrim(sii.item_name) = ANY(%(items)s)))
ORDER BY 1
"""

DASHBOARD_CASHIERS_SQL = """
SELECT DISTINCT split_part(rtrim(si.custom_cashier), '@', 1) AS value
FROM staging."tabSales Invoice" si
WHERE si.docstatus = 1 AND btrim(COALESCE(si.custom_cashier, '')) <> ''
  AND si.posting_date BETWEEN %(start)s AND %(end)s
  AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
  AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
  AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
  AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
  AND (%(items)s::text[] IS NULL OR EXISTS (SELECT 1 FROM staging."tabSales Invoice Item" sii
       WHERE sii.parent = si.name AND rtrim(sii.item_name) = ANY(%(items)s)))
ORDER BY 1
"""

DASHBOARD_DRIVERS_SQL = """
SELECT DISTINCT rtrim(si.custom_billto_driver) AS value
FROM staging."tabSales Invoice" si
WHERE si.docstatus = 1 AND btrim(COALESCE(si.custom_billto_driver, '')) <> ''
  AND si.posting_date BETWEEN %(start)s AND %(end)s
  AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
  AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
  AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
  AND (%(items)s::text[] IS NULL OR EXISTS (SELECT 1 FROM staging."tabSales Invoice Item" sii
       WHERE sii.parent = si.name AND rtrim(sii.item_name) = ANY(%(items)s)))
  AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
ORDER BY 1
"""

DASHBOARD_ITEMS_SQL = """
SELECT DISTINCT rtrim(sii.item_name) AS item_name
FROM staging."tabSales Invoice" si
JOIN staging."tabSales Invoice Item" sii ON sii.parent = si.name
WHERE si.docstatus = 1 AND sii.item_name IS NOT NULL
  AND si.posting_date BETWEEN %(start)s AND %(end)s
  AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
      AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
      AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
      AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
      AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
ORDER BY 1
"""


# ---------------------------------------------------------------------------
# HO Dashboard - Payment Collection: payments received per bucket and payment method.
# Same once-per-payment, item-split logic as DASHBOARD_PAYMENTS_SQL, so the unfiltered
# total equals the Payments KPI. Day bucket = Payment Entry posting_date; hour bucket =
# hour of its creation timestamp (always on the posting date in the warehouse).
# Methods: Cash | Card (Card, Manual Card, CC Manual) | Other (anything else).
# ---------------------------------------------------------------------------
_DASHBOARD_PAYMENT_BUCKET_DAY = "to_char(posting_date, 'YYYY-MM-DD')"
_DASHBOARD_PAYMENT_BUCKET_HOUR = (
    "to_char(posting_date, 'YYYY-MM-DD') || ' ' || "
    "lpad(extract(hour from creation)::int::text, 2, '0') || ':00'"
)

_DASHBOARD_COLLECTION_SQL = """
WITH pe AS (
    SELECT name, rtrim(party_name) AS party_name, total_allocated_amount,
           COALESCE(NULLIF(site_code, ''), NULLIF(custom_so_site, ''),
           CASE left(name, 2) WHEN '12' THEN '2112' WHEN '17' THEN '2117' WHEN '32' THEN '2132' END) AS site,
           {bucket} AS bucket,
           CASE WHEN mode_of_payment = 'Cash' THEN 'Cash'
                WHEN mode_of_payment IN ('Card', 'Manual Card', 'CC Manual') THEN 'Card'
                ELSE 'Other' END AS method
    FROM staging."tabPayment Entry"
    WHERE posting_date BETWEEN %(start)s AND %(end)s
      AND docstatus = 1 AND payment_type = 'Receive'
),
refs AS (
    SELECT per.parent, per.reference_name, SUM(per.allocated_amount) AS alloc
    FROM staging."tabPayment Entry Reference" per
    JOIN pe ON pe.name = per.parent
    WHERE per.reference_doctype = 'Sales Invoice'
    GROUP BY per.parent, per.reference_name
),
inv AS (
    SELECT sii.parent, SUM(sii.amount) AS total_amount, COUNT(*) AS n_items
    FROM staging."tabSales Invoice Item" sii
    WHERE sii.parent IN (SELECT reference_name FROM refs)
    GROUP BY sii.parent
),
split AS (
    SELECT pe.bucket, pe.method, rtrim(si.customer_name) AS customer_name, rtrim(sii.item_name) AS item_name,
           r.alloc * CASE WHEN inv.total_amount <> 0
                          THEN sii.amount / inv.total_amount
                          ELSE 1.0 / inv.n_items END AS amount,
           si.custom_site AS site, si.custom_distribution_channel AS channel,
           rtrim(si.custom_billto_driver) AS driver, split_part(rtrim(si.custom_cashier), '@', 1) AS cashier
    FROM refs r
    JOIN pe                                   ON pe.name = r.parent
    JOIN staging."tabSales Invoice" si        ON si.name = r.reference_name
    JOIN staging."tabSales Invoice Item" sii  ON sii.parent = r.reference_name
    JOIN inv                                  ON inv.parent = r.reference_name
),
rest AS (
    SELECT pe.name, pe.bucket, pe.method, pe.party_name, pe.site,
           pe.total_allocated_amount - COALESCE(x.alloc, 0) AS amount
    FROM pe
    LEFT JOIN (SELECT parent, SUM(alloc) AS alloc FROM refs GROUP BY parent) x
           ON x.parent = pe.name
),
so_inv AS (
    -- the part of a payment not allocated to an invoice, but linked to a Sales Order:
    -- when exactly one submitted invoice was raised from that order, it belongs to that invoice
    SELECT rest.name AS pe_name, MIN(si.name) AS inv
    FROM rest
    JOIN staging."tabPayment Entry Reference" per
      ON per.parent = rest.name AND per.reference_doctype = 'Sales Order'
    JOIN staging."tabSales Invoice" si
      ON si.custom_sales_order = per.reference_name AND si.docstatus = 1 AND si.is_return = 0
    WHERE abs(rest.amount) > 0.005
    GROUP BY rest.name
    HAVING COUNT(DISTINCT si.name) = 1
),
so_items AS (
    SELECT sii.parent, SUM(sii.amount) AS total_amount, COUNT(*) AS n_items
    FROM staging."tabSales Invoice Item" sii
    WHERE sii.parent IN (SELECT inv FROM so_inv)
    GROUP BY sii.parent
),
rest_split AS (
    SELECT rest.bucket, rest.method, rtrim(si.customer_name) AS customer_name, rtrim(sii.item_name) AS item_name,
           rest.amount * CASE WHEN so_items.total_amount <> 0
                              THEN sii.amount / so_items.total_amount
                              ELSE 1.0 / so_items.n_items END AS amount,
           si.custom_site AS site, si.custom_distribution_channel AS channel,
           rtrim(si.custom_billto_driver) AS driver, split_part(rtrim(si.custom_cashier), '@', 1) AS cashier
    FROM rest
    JOIN so_inv                               ON so_inv.pe_name = rest.name
    JOIN staging."tabSales Invoice" si        ON si.name = so_inv.inv
    JOIN staging."tabSales Invoice Item" sii  ON sii.parent = si.name
    JOIN so_items                             ON so_items.parent = si.name
),
unassigned AS (
    SELECT rest.bucket, rest.method, rest.party_name AS customer_name, NULL::text AS item_name, rest.amount,
           rest.site, NULL::text AS channel, NULL::text AS driver, NULL::text AS cashier
    FROM rest
    WHERE rest.name NOT IN (SELECT pe_name FROM so_inv)
),
rows AS (SELECT * FROM split UNION ALL SELECT * FROM rest_split UNION ALL SELECT * FROM unassigned)
SELECT bucket, method, SUM(amount) AS amount
FROM rows
WHERE (%(customers)s::text[] IS NULL OR rtrim(customer_name) = ANY(%(customers)s))
  AND (%(items)s::text[] IS NULL OR rtrim(item_name) = ANY(%(items)s))
  AND (%(sites)s::text[] IS NULL OR site = ANY(%(sites)s))
  AND (%(channels)s::text[] IS NULL OR channel = ANY(%(channels)s))
  AND (%(drivers)s::text[] IS NULL OR driver = ANY(%(drivers)s))
  AND (%(cashiers)s::text[] IS NULL OR cashier = ANY(%(cashiers)s))
GROUP BY 1, 2
ORDER BY 1, 2
"""


def select_dashboard_collection(granularity):
    """Payments received per day ('day') or per hour ('hour') and payment method."""
    bucket = _DASHBOARD_PAYMENT_BUCKET_HOUR if granularity == "hour" else _DASHBOARD_PAYMENT_BUCKET_DAY
    return _DASHBOARD_COLLECTION_SQL.format(bucket=bucket)


# ---------------------------------------------------------------------------
# HO Dashboard - Payment modes: the Payment Collection query (same once-per-payment, item-split,
# Sales-Order-attributed logic, so the total equals the Payments KPI) grouped by customer, hour of
# day and mode instead of by day and method.
# Modes: Card | Cash | Manual Card (Manual Card + CC Manual) | Other (anything else).
# Hour = hour of the Payment Entry creation timestamp, same as the Payment Collection hourly view.
# ---------------------------------------------------------------------------
PAYMENT_MODES = ("Card", "Cash", "Manual Card", "Other")


def _payment_modes_sql():
    sql = _DASHBOARD_COLLECTION_SQL.replace("{bucket}", "lpad(extract(hour from creation)::int::text, 2, '0')")
    old_case = (
        "CASE WHEN mode_of_payment = 'Cash' THEN 'Cash'\n"
        "                WHEN mode_of_payment IN ('Card', 'Manual Card', 'CC Manual') THEN 'Card'\n"
        "                ELSE 'Other' END AS method"
    )
    new_case = (
        "CASE WHEN mode_of_payment = 'Cash' THEN 'Cash'\n"
        "                WHEN mode_of_payment = 'Card' THEN 'Card'\n"
        "                WHEN mode_of_payment IN ('Manual Card', 'CC Manual') THEN 'Manual Card'\n"
        "                ELSE 'Other' END AS method"
    )
    assert sql.count(old_case) == 1
    sql = sql.replace(old_case, new_case)
    # the final SELECT groups by customer as well
    tail_old = "SELECT bucket, method, SUM(amount) AS amount\nFROM rows\n"
    assert sql.count(tail_old) == 1 and sql.endswith("GROUP BY 1, 2\nORDER BY 1, 2\n")
    sql = sql.replace(tail_old, "SELECT customer_name, bucket, method, SUM(amount) AS amount\nFROM rows\n")
    return sql[: -len("GROUP BY 1, 2\nORDER BY 1, 2\n")] + "GROUP BY 1, 2, 3\n"


DASHBOARD_PAYMENT_MODES_SQL = _payment_modes_sql()


# ---------------------------------------------------------------------------
# HO Dashboard - Channels: the same measures as the other cards, grouped by site + distribution channel.
#   sales       = net sales (returns netted off), items-split          (same basis as Net Sales)
#   returns     = value / count of return invoices                      (same basis as Returns)
#   collected   = payments received, via the invoice each payment is allocated to (Payments KPI basis);
#                 payments linked to no invoice have no channel and appear under channel NULL
#   outstanding = open balance                                          (Outstanding KPI basis)
# All of them respect every filter (range, Customer, Item, Site, Channel), so each sums to its KPI.
# ---------------------------------------------------------------------------
DASHBOARD_CHANNEL_SALES_SQL = """
WITH base AS (
    SELECT si.name, si.is_return, si.custom_site AS site, si.custom_distribution_channel AS channel, si.grand_total
    FROM staging."tabSales Invoice" si
    WHERE si.docstatus = 1
      AND si.posting_date BETWEEN %(start)s AND %(end)s
      AND (%(customers)s::text[] IS NULL OR rtrim(si.customer_name) = ANY(%(customers)s))
      AND (%(sites)s::text[] IS NULL OR si.custom_site = ANY(%(sites)s))
      AND (%(channels)s::text[] IS NULL OR si.custom_distribution_channel = ANY(%(channels)s))
      AND (%(drivers)s::text[] IS NULL OR rtrim(si.custom_billto_driver) = ANY(%(drivers)s))
      AND (%(cashiers)s::text[] IS NULL OR split_part(rtrim(si.custom_cashier), '@', 1) = ANY(%(cashiers)s))
),
lines AS (
    SELECT sii.parent, rtrim(sii.item_name) AS item_name, sii.amount,
           SUM(sii.amount) OVER (PARTITION BY sii.parent) AS tot,
           COUNT(*)        OVER (PARTITION BY sii.parent) AS n
    FROM staging."tabSales Invoice Item" sii JOIN base ON base.name = sii.parent
),
rows AS (
    SELECT b.name, b.is_return, b.site, b.channel,
           b.grand_total * CASE WHEN l.tot <> 0 THEN l.amount / l.tot ELSE 1.0 / l.n END AS amount
    FROM base b JOIN lines l ON l.parent = b.name
    WHERE (%(items)s::text[] IS NULL OR l.item_name = ANY(%(items)s))
)
SELECT site, channel,
       SUM(amount) AS amount,
       COUNT(DISTINCT name) FILTER (WHERE is_return = 0) AS invoices,
       -SUM(amount) FILTER (WHERE is_return = 1) AS returned,
       COUNT(DISTINCT name) FILTER (WHERE is_return = 1) AS return_invoices
FROM rows
GROUP BY 1, 2
"""


def _channel_collected_sql():
    sql = DASHBOARD_PAYMENTS_SQL
    assert sql.endswith(_PAY_TAIL)
    head = "SELECT COALESCE(SUM(amount), 0)\nFROM rows\n"
    assert _PAY_TAIL.startswith(head)
    where = _PAY_TAIL[len(head):]  # the Customer / Item / Site / Channel row filters, unchanged
    return sql[: -len(_PAY_TAIL)] + "SELECT site, channel, SUM(amount) AS amount\nFROM rows\n" + where + "GROUP BY 1, 2\n"


def _channel_outstanding_sql():
    sql = DASHBOARD_OUTSTANDING_SQL
    for old, new in (
        ("SELECT si.name, rtrim(si.customer_name) AS customer_name, si.outstanding_amount AS oa",
         "SELECT si.name, rtrim(si.customer_name) AS customer_name, si.custom_site AS site,\n           si.custom_distribution_channel AS channel, si.outstanding_amount AS oa"),
        ("SELECT inv.name, inv.customer_name,", "SELECT inv.name, inv.customer_name, inv.site, inv.channel,"),
        ("SELECT o.customer_name, i.item_name,", "SELECT o.customer_name, o.site, o.channel, i.item_name,"),
    ):
        assert sql.count(old) == 1, old
        sql = sql.replace(old, new)
    assert sql.endswith(_KPI_TAIL)
    tail = (
        "SELECT site, channel, SUM(amount) AS amount\nFROM rows\n"
        "WHERE (%(customers)s::text[] IS NULL OR customer_name = ANY(%(customers)s))\n"
        "  AND (%(items)s::text[] IS NULL OR item_name = ANY(%(items)s))\nGROUP BY 1, 2\n"
    )
    return sql[: -len(_KPI_TAIL)] + tail


DASHBOARD_CHANNEL_COLLECTED_SQL = _channel_collected_sql()
DASHBOARD_CHANNEL_OUTSTANDING_SQL = _channel_outstanding_sql()

# net sales per bucket and channel (Net Sales trend basis) for the channel-mix chart
_DASHBOARD_CHANNEL_TREND_SQL = _DASHBOARD_SALES_TREND_SQL.replace(
    "SELECT si.name, si.posting_date, si.posting_time, si.grand_total",
    "SELECT si.name, si.posting_date, si.posting_time, si.grand_total, si.custom_distribution_channel AS channel",
).replace(
    "SELECT {bucket} AS bucket,\n",
    "SELECT {bucket} AS bucket, b.channel AS channel,\n",
).replace("GROUP BY 1 ORDER BY 1", "GROUP BY 1, 2 ORDER BY 1, 2")
assert _DASHBOARD_CHANNEL_TREND_SQL.count("b.channel") == 1 and "GROUP BY 1, 2" in _DASHBOARD_CHANNEL_TREND_SQL


def select_dashboard_channel_trend(granularity):
    """Net sales per day ('day') or hour ('hour') and distribution channel."""
    bucket = _DASHBOARD_BUCKET_HOUR if granularity == "hour" else _DASHBOARD_BUCKET_DAY
    return _DASHBOARD_CHANNEL_TREND_SQL.format(bucket=bucket)


# ---------------------------------------------------------------------------
# HO Dashboard - Drivers: net sales / returns / outstanding per driver account (tabSales Invoice.custom_billto_driver,
# the field the HO Driver Report uses). Same bases and filters as the Channels queries; invoices without a driver
# have driver NULL (the service reports them separately so shares tie to Net Sales).
# ---------------------------------------------------------------------------
_DRIVER_EXPR = "NULLIF(rtrim(si.custom_billto_driver), '')"
# cashier = the user who billed the invoice ('7525@jaleel.com' -> '7525'); filled on every invoice
_CASHIER_EXPR = "NULLIF(split_part(rtrim(si.custom_cashier), '@', 1), '')"


def _swap(sql, pairs):
    for old, new in pairs:
        assert sql.count(old) == 1, old
        sql = sql.replace(old, new)
    return sql


def _dimension_sales_sql(expr):
    """Channel sales query, additionally grouped by `expr` (alias `dim`): rows are (site, channel, dim)."""
    return _swap(
        DASHBOARD_CHANNEL_SALES_SQL,
        (
            ("si.custom_distribution_channel AS channel, si.grand_total", f"si.custom_distribution_channel AS channel, {expr} AS dim, si.grand_total"),
            ("SELECT b.name, b.is_return, b.site, b.channel,", "SELECT b.name, b.is_return, b.site, b.channel, b.dim,"),
            ("SELECT site, channel,\n", "SELECT site, channel, dim,\n"),
            ("GROUP BY 1, 2\n", "GROUP BY 1, 2, 3\n"),
        ),
    )


def _dimension_outstanding_sql(expr):
    return _swap(
        DASHBOARD_CHANNEL_OUTSTANDING_SQL,
        (
            ("si.custom_distribution_channel AS channel,", f"si.custom_distribution_channel AS channel, {expr} AS dim,"),
            ("inv.site, inv.channel,", "inv.site, inv.channel, inv.dim,"),
            ("o.site, o.channel,", "o.site, o.channel, o.dim,"),
            ("SELECT site, channel, SUM", "SELECT site, channel, dim, SUM"),
            ("GROUP BY 1, 2\n", "GROUP BY 1, 2, 3\n"),
        ),
    )


def _dimension_trend_sql(expr):
    """Net sales per bucket and `expr` (the `channel` alias of the channel trend is reused for it)."""
    return _swap(_DASHBOARD_CHANNEL_TREND_SQL, (("si.custom_distribution_channel AS channel", f"{expr} AS channel"),))


DASHBOARD_DRIVER_SALES_SQL = _dimension_sales_sql(_DRIVER_EXPR)
DASHBOARD_DRIVER_OUTSTANDING_SQL = _dimension_outstanding_sql(_DRIVER_EXPR)
_DASHBOARD_DRIVER_TREND_SQL = _dimension_trend_sql(_DRIVER_EXPR)
DASHBOARD_CASHIER_SALES_SQL = _dimension_sales_sql(_CASHIER_EXPR)
DASHBOARD_CASHIER_OUTSTANDING_SQL = _dimension_outstanding_sql(_CASHIER_EXPR)
_DASHBOARD_CASHIER_TREND_SQL = _dimension_trend_sql(_CASHIER_EXPR)


def _trend(sql, granularity):
    bucket = _DASHBOARD_BUCKET_HOUR if granularity == "hour" else _DASHBOARD_BUCKET_DAY
    return sql.format(bucket=bucket)


def select_dashboard_driver_trend(granularity):
    """Net sales per day ('day') or hour ('hour') and driver account."""
    return _trend(_DASHBOARD_DRIVER_TREND_SQL, granularity)


def select_dashboard_cashier_trend(granularity):
    """Net sales per day ('day') or hour ('hour') and cashier."""
    return _trend(_DASHBOARD_CASHIER_TREND_SQL, granularity)


def select_integration_sites():
    """Sites attached to HO: Jaleel Settings > Attached Store URL (`Site` column)."""
    return """
        SELECT DISTINCT TRIM(site) AS site_code
        FROM `tabAttached Store URL`
        WHERE parent = 'Jaleel Settings'
          AND parenttype = 'Jaleel Settings'
          AND parentfield = 'attached_store_url'
          AND IFNULL(TRIM(site), '') != ''
        ORDER BY site_code ASC
    """


def create_integration_site_config_table():
    return """
        CREATE TABLE IF NOT EXISTS integration_site_config (
            integration VARCHAR(64) NOT NULL,
            site_code   VARCHAR(32) NOT NULL,
            enabled     TINYINT(1) NOT NULL DEFAULT 0,
            updated     TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            PRIMARY KEY (integration, site_code)
        )
    """


def select_integration_site_config():
    return "SELECT integration, site_code, enabled FROM integration_site_config"


def delete_integration_site_config():
    return "DELETE FROM integration_site_config WHERE integration = %s"


def insert_integration_site_config():
    return """
        INSERT INTO integration_site_config (integration, site_code, enabled)
        VALUES (%s, %s, %s)
    """
