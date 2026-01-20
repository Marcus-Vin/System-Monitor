from datetime import datetime
from .metrics.cpu import CPUMetric
from .metrics.memory import MemoryMetric
from .metrics.disk import DiskMetric


class SystemMonitor:
    """Orquestrador das métricas do sistema."""
    
    def __init__(self, disk_path: str = None):
        """
        Inicializa o monitor com todas as métricas.
        
        Args:
            disk_path: Caminho do disco a monitorar (opcional).
                      Se não informado, usa o padrão do sistema.
        """
        self._cpu_metric = CPUMetric()
        self._memory_metric = MemoryMetric()
        self._disk_metric = DiskMetric() if disk_path is None else DiskMetric(path=disk_path)
    
    def snapshot(self) -> dict:
        """
        Captura um instantâneo completo do sistema.
        
        Returns:
            dict: Dicionário com todos os dados do sistema neste momento.
        """
        # Coleta dados de cada métrica
        cpu_data = self._cpu_metric.collect()
        memory_data = self._memory_metric.collect()
        disk_data = self._disk_metric.collect()
        
        # Monta e retorna o dicionário unificado
        return {
            "cpu": cpu_data,
            "ram": memory_data,
            "disk": disk_data,
            "timestamp": datetime.now()
        }
