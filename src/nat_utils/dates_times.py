from datetime import datetime, timedelta

def hora() -> str:
    """Retorna a hora atual no formato HH:MM:SS"""
    return datetime.now().strftime("%H:%M:%S")