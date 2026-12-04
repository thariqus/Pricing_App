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

