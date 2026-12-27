from backend.algorithms.planning import analyze
from backend.utils import today


def handle(academic):
    return {"analysis": analyze(academic.subjects(), academic.topics(), academic.tasks(), academic.sessions(), today())}
