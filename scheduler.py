import os
import time
import json
import logging
import subprocess
from dotenv import load_dotenv

load_dotenv()

CONFIG_FILE = os.getenv("SCHEDULER_CONFIG", "tasks.json")
LOG_FILE = os.getenv("SCHEDULER_LOG", "scheduler.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)


def load_tasks(path: str) -> list[dict]:
    if not os.path.exists(path):
        default_tasks = [
            {
                "name": "health-ping",
                "command": "python -c \"print('Heartbeat OK')\"",
                "interval_seconds": 60,
                "max_retries": 3,
                "retry_delay": 5
            }
        ]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(default_tasks, f, indent=2)
        return default_tasks

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def execute_with_retry(task: dict):
    name = task["name"]
    cmd = task["command"]
    max_retries = task.get("max_retries", 2)
    retry_delay = task.get("retry_delay", 3)

    for attempt in range(1, max_retries + 2):
        try:
            result = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            if result.returncode == 0:
                logging.info(f"[{name}] Ejecutado con éxito.")
                return
            logging.warning(f"[{name}] Intento {attempt} falló (código {result.returncode}): {result.stderr.strip()}")
        except Exception as e:
            logging.error(f"[{name}] Error en intento {attempt}: {e}")

        if attempt <= max_retries:
            time.sleep(retry_delay)

    logging.error(f"[{name}] Tarea abortada tras agotar los reintentos.")


def main():
    tasks = load_tasks(CONFIG_FILE)
    next_run = {t["name"]: 0.0 for t in tasks}
    logging.info(f"Scheduler iniciado con {len(tasks)} tarea(s) cargada(s).")

    try:
        while True:
            now = time.time()
            for task in tasks:
                name = task["name"]
                if now >= next_run[name]:
                    execute_with_retry(task)
                    next_run[name] = time.time() + task["interval_seconds"]
            time.sleep(0.5)
    except KeyboardInterrupt:
        logging.info("Scheduler detenido manualmente.")


if __name__ == "__main__":
    main()
