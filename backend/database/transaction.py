from backend.database.connection import execute


def transaction(statements):
    return execute("START TRANSACTION;\n" + ";\n".join(statements) + ";\nCOMMIT;")
