import os
import json
from datetime import datetime

class LoteProducao:
    def __init__(self, id_lote, reagente_principal, volume_litros, pureza_percentual):
        self.id_lote = id_lote
        self.reagente_principal = reagente_principal
        self.volume = float(volume_litros)
        self.pureza = float(pureza_percentual)
        self.data_processamento = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def validar_qualidade(self):
        return "APROVADO" if self.pureza >= 95.0 else "REPROVADO"

    def exportar_dicionario(self):
        return {
            "id_lote": self.id_lote,
            "reagente": self.reagente_principal,
            "volume_l": self.volume,
            "pureza_percentual": self.pureza,
            "status_qualidade": self.validar_qualidade(),
            "processado_em": self.data_processamento
        }


class AutomatizadorRelatorio:
    def __init__(self, nome_arquivo_saida="relatorio_producao.json"):
        self.arquivo_saida = nome_arquivo_saida
        self.lotes_processados = []

    def processar_dados_brutos(self, dados_brutos):
        print("[SISTEMA] Iniciando automação e leitura de dados brutos...")
        for dado in dados_brutos:
            lote = LoteProducao(
                id_lote=dado["id"],
                reagente_principal=dado["reagente"],
                volume_litros=dado["vol"],
                pureza_percentual=dado["pureza"]
            )
            self.lotes_processados.append(lote.exportar_dicionario())
            print(f"[OK] Lote {lote.id_lote} processado e analisado.")

    def gerar_relatorio_final(self):
        try:
            with open(self.arquivo_saida, "w", encoding="utf-8") as f:
                json.dump(self.lotes_processados, f, indent=4, ensure_ascii=False)
            print(f"\n[SUCESSO] Relatório de automação gerado com êxito em: '{self.arquivo_saida}'")
        except Exception as e:
            print(f"[ERRO] Falha ao exportar relatório: {e}")


if __name__ == "__main__":
    dados_da_fabrica = [
        {"id": "LT-2026-01", "reagente": "Ácido Sulfúrico (H2SO4)", "vol": 1500, "pureza": 98.5},
        {"id": "LT-2026-02", "reagente": "Hidróxido de Sódio (NaOH)", "vol": 800, "pureza": 94.2},
        {"id": "LT-2026-03", "reagente": "Etanol Industrial", "vol": 2200, "pureza": 99.1}
    ]

    gerenciador = AutomatizadorRelatorio()
    gerenciador.processar_dados_brutos(dados_da_fabrica)
    gerenciador.gerar_relatorio_final()
