"""Explicit dispatch for every action exposed by the browser."""
from backend.auth.auth_service import AuthService
from backend.auth import auth_controller
from backend.database.connection import Database
from backend.models.academic import AcademicData
from backend.services.subject_service import SubjectService
from backend.services.planner_service import PlannerService
from backend.controllers import subject_controller, planner_controller, calendar_controller, profile_controller
from backend.controllers import dashboard_controller, analytics_controller, simulation_controller, reflection_controller
from backend.utils import ApiError
from backend.middleware.auth_middleware import require_user

SUBJECT_ACTIONS = {"subject_add", "subject_edit", "subject_delete", "unit_add", "unit_edit", "unit_delete",
                   "topic_add", "topic_edit", "topic_delete", "import"}
PLANNER_ACTIONS = {"generate", "task_done", "topic_toggle"}
PROFILE_ACTIONS = {"profile", "avatar", "logout", "delete_account", "session", "assessment", "reflection"}


def dispatch(action, data, token=""):
    if not isinstance(action, str) or not isinstance(data, dict):
        raise ApiError("Invalid request.")
    db = Database()
    auth = AuthService(db)
    if action in ("register", "login"):
        return auth_controller.handle(action, data, auth)
    if action not in SUBJECT_ACTIONS | PLANNER_ACTIONS | PROFILE_ACTIONS | {"dashboard", "analytics", "calendar", "pdf", "simulate"}:
        raise ApiError("Unknown action.", 404)
    user = require_user(auth, token)
    academic = AcademicData(db, user["id"])
    if action in SUBJECT_ACTIONS:
        return subject_controller.handle(action, data, SubjectService(db, academic))
    planner = PlannerService(db, academic, user["daily_minutes"])
    if action in PLANNER_ACTIONS:
        return planner_controller.handle(action, data, planner)
    if action in ("calendar", "pdf"):
        return calendar_controller.handle(action, data, planner)
    if action in PROFILE_ACTIONS:
        if action == "reflection":
            return reflection_controller.handle(data, user, db)
        return profile_controller.handle(action, data, user, db, auth, academic, token)
    if action == "dashboard":
        return dashboard_controller.handle(user, academic)
    if action == "analytics":
        return analytics_controller.handle(academic)
    return simulation_controller.handle(data, academic)
