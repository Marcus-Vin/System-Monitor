import psutil
from .base import Metric


class CPUMetric(Metric):
    """Métrica de CPU."""
    
    def collect(self) -> dict:
        """
        Coleta dados de CPU.
        
        Returns:
            dict: {"percent": float, "cores": int}
        """
        return {
            "percent": psutil.cpu_percent(interval=0.1),
            "cores": psutil.cpu_count()
        }
