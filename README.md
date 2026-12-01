# ⚙️ Task Scheduler CLI

Automatizador ligero de tareas recurrentes construido en **Python** con ejecución por intervalos configurables, sistema de reintentos ante fallos y registro persistente en logs.

## ✨ Características

* **Intervalos configurables (`tasks.json`):** Define comandos independientes con su propio ciclo de ejecución en segundos.
* **Reintentos automáticos:** Reintenta tareas fallidas antes de marcarlas como error crítico.
* **Logs duales:** Registra eventos simultáneamente en consola y en archivo (`scheduler.log`).

## 🚀 Instalación y Uso

1. Clona el repositorio y entra a la carpeta:

   ```bash
   git clone [https://github.com/kurcof/task-scheduler-cli.git](https://github.com/kurcof/task-scheduler-cli.git)
   cd task-scheduler-cli
