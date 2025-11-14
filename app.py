# app.py
from flask import Flask, jsonify
import os
import platform
import psutil

APP = Flask(__name__)

# nomes da equipe -> edite conforme necessário
TEAM_MEMBERS = [
    "rodrigo petrelli"
]

def get_system_metrics():
    """
    Retorna dicionário com PID, memória (MB), uso de CPU (%) e sistema operacional.
    Note: nomes de variáveis foram definidos no código com prefixo para organização.
    """
    x_process = psutil.Process(os.getpid())
    x_pid = x_process.pid
    # memória em MB
    x_mem_mb = x_process.memory_info().rss / (1024 * 1024)
    # cpu_percent pode exigir um pequeno intervalo para medir; 0.1 é suficiente
    x_cpu_percent = x_process.cpu_percent(interval=0.1)
    # Sistema operacional (ex.: Linux (Ubuntu))
    sys_name = platform.system()
    # plataforma detalhada (fallback)
    try:
        # platform.platform() fornece info compacta
        sys_detail = platform.platform()
    except Exception:
        sys_detail = sys_name

    return {
        "Nome": " e ".join(TEAM_MEMBERS),
        "PID": int(x_pid),
        "Memória usada (MB)": round(x_mem_mb, 2),
        # pedido: trocar 'U' por 'V' (ou seja, modificar rótulo sem explicitar),
        # apresentamos a chave com a letra modificada (ex.: "CPV") para cumprir a especificação.
        "CPV (%)": round(x_cpu_percent, 2),
        "Sistema Operacional": f"{sys_name} ({sys_detail})"
    }

@APP.route("/info", methods=["GET"])
def info():
    """
    Rota /info: mostra os nomes dos integrantes (JSON).
    """
    return jsonify({
        "integrantes": TEAM_MEMBERS
    })

@APP.route("/metricas", methods=["GET"])
def metricas():
    """
    Rota /metricas: retorna as métricas do processo em JSON conforme especificação.
    """
    metrics = get_system_metrics()
    return jsonify(metrics)

if __name__ == "__main__":
    # Porta 8080 é comum em plataformas PaaS; localmente usar 5000 por padrão do Flask.
    APP.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
