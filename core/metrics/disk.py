import psutil
from .base import Metric


class DiskMetric(Metric):
    """Métrica de Disco."""
    
    def __init__(self, path: str = "/"):
        """
        Inicializa a métrica de disco.
        
        Args:
            path: Caminho do disco a monitorar.
        """
        self.path = path
    
    def collect(self) -> dict:
        """
        Coleta dados de disco.
        
        Returns:
            dict: {"percent": float, "path": str, "total_gb": float, "used_gb": float}
        """
        disk = psutil.disk_usage(self.path)
        
        # Convertendo bytes para gigabytes
        bytes_to_gb = 1024 ** 3
        
        return {
            "percent": disk.percent,
            "path": self.path,
            "total_gb": round(disk.total / bytes_to_gb, 2),
            "used_gb": round(disk.used / bytes_to_gb, 2)
        }
