## this config file ##

CATALOG =  "project4"
CDC_SCHEMA = "cdc_schema"
GOLD_SCHEMA= "gold_schema"


BRONZE_TABLE  = "{CATALOG}.{CDC_SCHEMA}.bronze_orders_cdc"
SILVER_TABLE  = "{CATALOG}.{CDC_SCHEMA}.orders_current"
GOLD_TABLE    = "{CATALOG}.{GOLD_SCHEMA}.daily_orders_metrics}"

LANDING_PATH = "/Volumes/project4/cdc_schema/raw_data"
