def handle(action, data, subjects):
    if action in ("subject_add", "subject_edit"):
        subjects.subject(data, action.endswith("edit"))
    elif action in ("unit_add", "unit_edit"):
        subjects.unit(data, action.endswith("edit"))
    elif action in ("topic_add", "topic_edit"):
        subjects.topic(data, action.endswith("edit"))
    elif action in ("subject_delete", "unit_delete", "topic_delete"):
        subjects.delete(action.split("_")[0], data.get("id"))
    elif action == "import":
        subjects.import_semester()
    return {"ok": True}
