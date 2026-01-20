from typing import Any, Callable, Dict, Optional

import streamlit as st

from ui.base import BaseUI
import time


class StreamlitUI(BaseUI):
    """Implementação de UI usando Streamlit."""

    def __init__(self):
        st.set_page_config(layout="wide")
        self.metricas: Dict[str, Dict[str, Any]] = {}
        self.atualizar_callback: Optional[Callable] = None

    def adicionar_metrica(self, nome: str, dados: Dict[str, Any]) -> None:
        """Adiciona uma métrica para ser exibida.
        
        Args:
            nome: Nome identificador da métrica (ex: "CPU", "Memória")
            dados: Dicionário com os dados da métrica
                   Chaves esperadas:
                   - uso_percentual: float (0-100)
                   - cores: int
                   - total_gb, usado_gb, livre_gb: float
        """
        self.metricas[nome] = dados

    def limpar_metricas(self) -> None:
        """Limpa todas as métricas armazenadas."""
        self.metricas.clear()

    def set_atualizar_callback(self, callback: Callable) -> None:
        """Define função a ser chamada para atualizar as métricas.
        
        Args:
            callback: Função sem parâmetros que atualiza as métricas
        """
        self.atualizar_callback = callback

    def exibir(self) -> None:
        """Renderiza todas as métricas na tela."""
        st.title("🖥️ Monitor do Sistema")

        st.divider()
        if self.atualizar_callback:
            self.atualizar_callback()

        if not self.metricas:
            st.warning("Nenhuma métrica adicionada.")
            return
        # Renderiza cada métrica
        for nome, dados in self.metricas.items():
            self._renderizar_metrica(nome, dados)
        time.sleep(2)
        st.rerun()

    def _renderizar_metrica(self, nome: str, dados: Dict[str, Any]) -> None:
        """Renderiza uma métrica individual.
        
        Args:
            nome: Nome da métrica
            dados: Dicionário com os dados da métrica
        """
        st.subheader(nome)

        # Cria colunas para exibir os dados
        colunas = st.columns(len(dados))

        for i, (chave, valor) in enumerate(dados.items()):
            with colunas[i]:
                # Formata o nome da chave para exibição
                label = chave.replace("_", " ").title()

                # Se for uso percentual, exibe com barra de progresso
                if "percent" in chave.lower():
                    st.metric(label, f"{valor:.1f}%")
                    st.progress(valor / 100)
                elif chave.lower() in ["total_gb", "used_gb"]:
                    st.metric(label, f"{valor:.1f} GB")
                else:
                    st.metric(label, valor)

        st.divider()
