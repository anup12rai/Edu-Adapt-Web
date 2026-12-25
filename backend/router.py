from backend.middleware.auth_middleware import require_user

ROUTES = {'register': 'auth', 'login': 'auth', 'logout': 'profile', 'profile': 'profile', 'delete_account': 'profile', 'subject_add': 'subject', 'subject_edit': 'subject', 'subject_delete': 'subject', 'unit_add': 'subject', 'topic_add': 'subject', 'unit_edit': 'subject', 'unit_delete': 'subject', 'topic_edit': 'subject', 'topic_delete': 'subject', 'import': 'subject', 'topic_toggle': 'task', 'task_done': 'task', 'session': 'task', 'assessment': 'task', 'generate': 'planner', 'calendar': 'calendar', 'pdf': 'calendar', 'dashboard': 'dashboard', 'analytics': 'analytics', 'simulate': 'simulation', 'reflection': 'reflection'}

def handle(action, data, token):
    group = ROUTES.get(action)
    if not group:
        raise ValueError("Unknown action.")
    user = None if group == "auth" else require_user(token)
    controller = globals()[group + "_controller"]
    return controller.handle(action, data, user, token)
