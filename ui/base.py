from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseUI(ABC):
    """Interface base para implementações de UI."""

    @abstractmethod
    def adicionar_metrica(self, nome: str, dados: Dict[str, Any]) -> None:
        """Adiciona uma métrica para ser exibida.
        
        Args:
            nome: Nome identificador da métrica (ex: "CPU", "Memória")
            dados: Dicionário com os dados da métrica
                   (ex: {"uso_percentual": 45.2, "cores": 8})
        """
        pass

    @abstractmethod
    def limpar_metricas(self) -> None:
        """Limpa todas as métricas armazenadas."""
        pass

    @abstractmethod
    def exibir(self) -> None:
        """Renderiza todas as métricas na tela."""
        pass
