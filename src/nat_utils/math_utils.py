def soma(a: float, b: float) -> float:
    return a + b

def subtracao(a: float, b: float) -> float:
    return a - b

def media(valores: list[float]) -> float:
    if not valores:
        raise ValueError("Lista vazia")
    return sum(valores) / len(valores)