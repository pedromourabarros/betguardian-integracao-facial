import json
from datetime import datetime
from pathlib import Path

def enviar_evento(nome_usuario: str, confianca: float):
    """Simula o envio de evento salvando em arquivo local (integração real)."""
    evento = {
        "usuario": nome_usuario,
        "confianca": round(float(confianca), 2),
        "acao": "Reconhecimento Facial",
        "data_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    log_path = Path(__file__).resolve().parent / "event_log.json"

    # Lê o arquivo atual, se existir
    if log_path.exists():
        with open(log_path, "r", encoding="utf-8") as f:
            try:
                logs = json.load(f)
            except json.JSONDecodeError:
                logs = []
    else:
        logs = []

    logs.append(evento)

    # Salva o novo evento
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=4, ensure_ascii=False)

    print(f"[log] Evento salvo: {evento}")
