import psutil
from .base import Metric


class MemoryMetric(Metric):
    """Métrica de Memória RAM."""
    
    def collect(self) -> dict:
        """
        Coleta dados de memória.
        
        Returns:
            dict: {"percent": float, "total_gb": float, "used_gb": float}
        """
        memory = psutil.virtual_memory()
        
        # Convertendo bytes para gigabytes
        bytes_to_gb = 1024 ** 3
        
        return {
            "percent": memory.percent,
            "total_gb": round(memory.total / bytes_to_gb, 2),
            "used_gb": round(memory.used / bytes_to_gb, 2)
        }
