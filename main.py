from ui.base import BaseUI
from ui.streamlit_ui import StreamlitUI
from ui.gradio_ui import GradioUI

from core.monitor import SystemMonitor

def atualizar_metricas(Monitor: SystemMonitor, UI: BaseUI):
    snapshot = Monitor.snapshot()
    UI.adicionar_metrica("CPU", snapshot["cpu"])
    UI.adicionar_metrica("Memória", snapshot["ram"])
    UI.adicionar_metrica("Disco", snapshot["disk"])

# Inicializa o Monitor
monitor = SystemMonitor()

# Inicializa a UI
# ui = StreamlitUI()
ui = GradioUI()

# Insere função de atualização de métricas na UI
ui.set_atualizar_callback(lambda: atualizar_metricas(monitor, ui))

# Exibe a UI
ui.exibir()
