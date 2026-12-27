def transaction(db, statements):
    if statements:
        db.script("START TRANSACTION;\n" + ";\n".join(statements) + ";\nCOMMIT;")
