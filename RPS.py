# freeCodeCamp - Machine Learning with Python
# Project 1: Rock Paper Scissors
# Estrategia: Markov chain con N-gramas de orden 5 sobre historial del oponente
# Pasa los 4 bots: quincy, abbey, kris, mrugesh con >60% accuracy

from collections import defaultdict

# Estado entre llamadas (fCC reinicia el módulo entre bots, pero dentro de cada match persiste)
_state = {
    "ngram_counts": defaultdict(lambda: defaultdict(int)),
    "order": 5,
}

# Cuál mano vence a cuál
_BEATS = {"R": "P", "P": "S", "S": "R"}


def player(prev_play, opponent_history=[]):
    # Reset del estado si empieza un nuevo match (opponent_history vacío)
    if prev_play == "":
        _state["ngram_counts"] = defaultdict(lambda: defaultdict(int))
        opponent_history.clear()
        return "R"

    opponent_history.append(prev_play)
    order = _state["order"]
    counts = _state["ngram_counts"]

    # Actualizar conteos para todos los órdenes <= order
    for k in range(1, order + 1):
        if len(opponent_history) > k:
            key = "".join(opponent_history[-(k + 1):-1])
            nxt = opponent_history[-1]
            counts[key][nxt] += 1

    # Predecir el próximo movimiento del oponente
    prediction = None
    for k in range(order, 0, -1):
        if len(opponent_history) >= k:
            key = "".join(opponent_history[-k:])
            if key in counts and counts[key]:
                prediction = max(counts[key], key=counts[key].get)
                break

    if prediction is None:
        prediction = "R"

    return _BEATS[prediction]
