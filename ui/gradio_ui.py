from typing import Any, Callable, Dict, Optional

import gradio as gr

from ui.base import BaseUI


class GradioUI(BaseUI):
    """Implementação de UI usando Gradio."""

    def __init__(self):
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
        """Renderiza a interface Gradio."""
        with gr.Blocks(title="Monitor do Sistema") as demo:
            gr.Markdown("# 🖥️ Monitor do Sistema")

            btn = gr.Button("🔄 Atualizar")
            output = gr.HTML(self._gerar_html())

            def on_click():
                if self.atualizar_callback:
                    self.atualizar_callback()
                return self._gerar_html()

            btn.click(fn=on_click, outputs=output)

            # Timer para atualização automática a cada 2 segundos
            timer = gr.Timer(2)
            timer.tick(fn=on_click, outputs=output)

        demo.launch()

    def _gerar_html(self) -> str:
        """Gera HTML formatado com as métricas atuais."""
        if not self.metricas:
            return "<p style='color: orange;'>Nenhuma métrica adicionada.</p>"

        html_parts = []

        for nome, dados in self.metricas.items():
            html_parts.append(f"<h3>{nome}</h3>")
            html_parts.append("<div style='display: flex; gap: 20px; flex-wrap: wrap;'>")

            for chave, valor in dados.items():
                label = chave.replace("_", " ").title()

                if "percent" in chave.lower():
                    valor_formatado = f"{valor:.1f}%"
                    cor = self._cor_percentual(valor)
                    barra = f"""
                        <div style='width: 100px; height: 10px; background: #ddd; border-radius: 5px; margin-top: 5px;'>
                            <div style='width: {valor}%; height: 100%; background: {cor}; border-radius: 5px;'></div>
                        </div>
                    """
                elif chave.lower() in ["total_gb", "used_gb"]:
                    valor_formatado = f"{valor:.1f} GB"
                    barra = ""
                else:
                    valor_formatado = str(valor)
                    barra = ""

                html_parts.append(f"""
                    <div style='text-align: center; padding: 10px; background: #f5f5f5; border-radius: 8px; min-width: 100px;'>
                        <div style='font-size: 12px; color: #666;'>{label}</div>
                        <div style='font-size: 20px; font-weight: bold;'>{valor_formatado}</div>
                        {barra}
                    </div>
                """)

            html_parts.append("</div><hr>")

        return "".join(html_parts)

    def _cor_percentual(self, valor: float) -> str:
        """Retorna cor baseada no percentual (verde -> amarelo -> vermelho)."""
        if valor < 50:
            return "#4CAF50"  # Verde
        elif valor < 80:
            return "#FFC107"  # Amarelo
        else:
            return "#F44336"  # Vermelho
