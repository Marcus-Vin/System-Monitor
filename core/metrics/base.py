from abc import ABC, abstractmethod


class Metric(ABC):
    """Classe abstrata base para todas as métricas."""
    
    @abstractmethod
    def collect(self) -> dict:
        """
        Coleta os dados da métrica.
        
        Returns:
            dict: Dicionário com os dados coletados da métrica específica.
        """
        pass
