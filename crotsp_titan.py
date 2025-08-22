import logging
import json
import time

# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()]
)

def load_config():
    try:
        with open("config.json", "r") as f:
            return json.load(f)
    except Exception as e:
        logging.error(f"Error cargando config.json: {e}")
        return {}

def main():
    logging.info("🚀 Iniciando CROTSP TITAN SURRC...")
    config = load_config()

    if not config:
        logging.warning("⚠️ No hay configuración cargada. Revisa config.json")
        return

    logging.info(f"Configuración cargada: {config}")

    try:
        while True:
            logging.info("📡 Escaneando mercado...")
            time.sleep(10)
    except KeyboardInterrupt:
        logging.info("🛑 Bot detenido manualmente.")

if __name__ == "__main__":
    main()
