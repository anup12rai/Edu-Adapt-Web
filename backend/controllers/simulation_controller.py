from backend.services.simulation_service import simulate


def handle(data, academic):
    return simulate(academic, data)
