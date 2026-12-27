"""Excecao comum do dominio, sem dependencia entre fluxo e inventario."""


class FluxoBloqueado(ValueError):
    pass


class HashEsperadoAusente(FluxoBloqueado):
    """O hash_esperado esta vazio ou ausente (a checagem seria pulada)."""
