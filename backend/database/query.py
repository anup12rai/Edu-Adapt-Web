import datetime as dt
import json
from backend.database.connection import execute



def literal(value):
    if value is None:
        return "NULL"
    if isinstance(value, int):
        return str(value)
    return "CONVERT(0x" + str(value).encode("utf-8").hex() + " USING utf8mb4)" if str(value) else "''"

def sql(statement):
    return execute(statement)

def rows(query, fields):
    # Each result row is a JSON object, preserving Unicode and embedded newlines.
    pairs = ",".join("'" + key + "'," + expression for key, expression in fields.items())
    result = sql("SELECT JSON_OBJECT(" + pairs + ") " + query)
    return [json.loads(line) for line in result.splitlines()] if result else []
