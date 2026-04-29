"""
Sistema de Automação Industrial - Gestão de Peças e Qualidade
=============================================================
Autor: Sistema Automatizado
Descrição: Valida critérios de qualidade (peso, cor, comprimento),
           gerencia armazenamento em caixas e gera relatórios de produtividade.
"""

# ─────────────────────────────────────────────
#  CONSTANTES DE NEGÓCIO
# ─────────────────────────────────────────────
PESO_MINIMO_G    = 95.0
PESO_MAXIMO_G    = 105.0
CORES_ACEITAS    = {"azul", "verde"}
COMP_MINIMO_CM   = 10.0
COMP_MAXIMO_CM   = 20.0
CAPACIDADE_CAIXA = 10

# ─────────────────────────────────────────────
#  ESTRUTURAS DE DADOS GLOBAIS
# ─────────────────────────────────────────────
pecas_cadastradas: list[dict] = []   # todas as peças registradas
caixas_fechadas:   list[list] = []   # caixas já lotadas
caixa_atual:       list[dict] = []   # caixa em montagem (< 10 peças aprovadas)
contador_id = 1                      # auto-incremento de ID


# ═══════════════════════════════════════════════════════════════════
#  FUNÇÕES DE VALIDAÇÃO
# ═══════════════════════════════════════════════════════════════════

def validar_peso(peso: float) -> bool:
    """Retorna True se o peso estiver dentro do intervalo permitido."""
    return PESO_MINIMO_G <= peso <= PESO_MAXIMO_G


def validar_cor(cor: str) -> bool:
    """Retorna True se a cor for Azul ou Verde (case-insensitive)."""
    return cor.strip().lower() in CORES_ACEITAS


def validar_comprimento(comprimento: float) -> bool:
    """Retorna True se o comprimento estiver dentro do intervalo permitido."""
    return COMP_MINIMO_CM <= comprimento <= COMP_MAXIMO_CM


def avaliar_peca(peso: float, cor: str, comprimento: float) -> tuple[bool, list[str]]:
    """
    Avalia todos os critérios de uma peça.
    Retorna (aprovada: bool, motivos_reprovacao: list[str]).
    """
    motivos = []
    if not validar_peso(peso):
        motivos.append(
            f"Peso fora do intervalo ({peso}g | permitido: {PESO_MINIMO_G}–{PESO_MAXIMO_G}g)"
        )
    if not validar_cor(cor):
        motivos.append(
            f"Cor inválida ('{cor}' | aceitas: Azul, Verde)"
        )
    if not validar_comprimento(comprimento):
        motivos.append(
            f"Comprimento fora do intervalo ({comprimento}cm | permitido: {COMP_MINIMO_CM}–{COMP_MAXIMO_CM}cm)"
        )
    aprovada = len(motivos) == 0
    return aprovada, motivos


# ═══════════════════════════════════════════════════════════════════
#  FUNÇÕES DE CAIXA
# ═══════════════════════════════════════════════════════════════════

def adicionar_peca_na_caixa(peca: dict) -> None:
    """Adiciona peça aprovada na caixa atual; fecha a caixa ao atingir capacidade."""
    global caixa_atual
    caixa_atual.append(peca)
    if len(caixa_atual) >= CAPACIDADE_CAIXA:
        fechar_caixa_atual()


def fechar_caixa_atual() -> None:
    """Move a caixa atual (mesmo incompleta) para a lista de caixas fechadas."""
    global caixa_atual
    if caixa_atual:
        caixas_fechadas.append(list(caixa_atual))
        numero = len(caixas_fechadas)
        print(f"\n  📦  Caixa #{numero} FECHADA com {len(caixas_fechadas[-1])} peça(s).")
        caixa_atual = []
    else:
        print("\n  ⚠️  Caixa atual está vazia – nada a fechar.")


# ═══════════════════════════════════════════════════════════════════
#  OPÇÕES DO MENU
# ═══════════════════════════════════════════════════════════════════

def cadastrar_peca() -> None:
    """Coleta dados de uma nova peça, valida e armazena."""
    global contador_id

    print("\n" + "─" * 45)
    print("  CADASTRO DE NOVA PEÇA")
    print("─" * 45)

    # ── Coleta de dados ──
    try:
        peso         = float(input("  Peso (g)         : "))
        cor          = input("  Cor              : ").strip()
        comprimento  = float(input("  Comprimento (cm) : "))
    except ValueError:
        print("\n  ❌ Entrada inválida. Peso e comprimento devem ser números.")
        return

    aprovada, motivos = avaliar_peca(peso, cor, comprimento)

    peca = {
        "id":          contador_id,
        "peso":        peso,
        "cor":         cor.capitalize(),
        "comprimento": comprimento,
        "aprovada":    aprovada,
        "motivos":     motivos,
    }

    pecas_cadastradas.append(peca)
    contador_id += 1

    # ── Feedback ao operador ──
    if aprovada:
        print(f"\n  ✅ Peça #{peca['id']} APROVADA e adicionada à caixa atual.")
        adicionar_peca_na_caixa(peca)
    else:
        print(f"\n  ❌ Peça #{peca['id']} REPROVADA:")
        for motivo in motivos:
            print(f"     • {motivo}")


def listar_pecas() -> None:
    """Exibe as peças cadastradas, filtradas por status."""
    if not pecas_cadastradas:
        print("\n  ⚠️  Nenhuma peça cadastrada ainda.")
        return

    print("\n" + "─" * 45)
    print("  FILTRAR LISTAGEM")
    print("─" * 45)
    print("  [1] Aprovadas")
    print("  [2] Reprovadas")
    print("  [3] Todas")
    filtro = input("  Escolha: ").strip()

    if filtro == "1":
        selecionadas = [p for p in pecas_cadastradas if p["aprovada"]]
        titulo = "PEÇAS APROVADAS"
    elif filtro == "2":
        selecionadas = [p for p in pecas_cadastradas if not p["aprovada"]]
        titulo = "PEÇAS REPROVADAS"
    else:
        selecionadas = pecas_cadastradas
        titulo = "TODAS AS PEÇAS"

    if not selecionadas:
        print("\n  ⚠️  Nenhuma peça encontrada para o filtro selecionado.")
        return

    print(f"\n{'─'*60}")
    print(f"  {titulo}  ({len(selecionadas)} peça(s))")
    print(f"{'─'*60}")
    cabecalho = f"  {'ID':>4} | {'Peso(g)':>8} | {'Cor':<8} | {'Comp(cm)':>8} | {'Status':<12}"
    print(cabecalho)
    print(f"  {'─'*4}   {'─'*8}   {'─'*8}   {'─'*8}   {'─'*12}")

    for p in selecionadas:
        status = "✅ Aprovada" if p["aprovada"] else "❌ Reprovada"
        linha = (
            f"  {p['id']:>4} | {p['peso']:>8.1f} | {p['cor']:<8} | "
            f"{p['comprimento']:>8.1f} | {status:<12}"
        )
        print(linha)
        if not p["aprovada"]:
            for motivo in p["motivos"]:
                print(f"         ↳ {motivo}")

    print(f"{'─'*60}")


def remover_peca() -> None:
    """Remove uma peça pelo ID (somente se ainda não estiver em caixa fechada)."""
    if not pecas_cadastradas:
        print("\n  ⚠️  Nenhuma peça cadastrada.")
        return

    try:
        id_remover = int(input("\n  ID da peça a remover: "))
    except ValueError:
        print("\n  ❌ ID inválido.")
        return

    # Verifica se a peça existe
    peca_alvo = next((p for p in pecas_cadastradas if p["id"] == id_remover), None)
    if peca_alvo is None:
        print(f"\n  ❌ Peça #{id_remover} não encontrada.")
        return

    # Verifica se está em caixa fechada (imutável)
    em_caixa_fechada = any(
        any(p["id"] == id_remover for p in caixa)
        for caixa in caixas_fechadas
    )
    if em_caixa_fechada:
        print(f"\n  ⚠️  Peça #{id_remover} já está em uma caixa FECHADA e não pode ser removida.")
        return

    # Remove da caixa atual (se estiver lá)
    global caixa_atual
    caixa_atual = [p for p in caixa_atual if p["id"] != id_remover]

    # Remove do registro principal
    pecas_cadastradas.remove(peca_alvo)
    print(f"\n  🗑️  Peça #{id_remover} removida com sucesso.")


def listar_caixas_fechadas() -> None:
    """Exibe o conteúdo de todas as caixas já fechadas."""
    if not caixas_fechadas:
        print("\n  ⚠️  Nenhuma caixa fechada ainda.")
        return

    print(f"\n{'═'*55}")
    print(f"  CAIXAS FECHADAS — Total: {len(caixas_fechadas)}")
    print(f"{'═'*55}")

    for numero, caixa in enumerate(caixas_fechadas, start=1):
        print(f"\n  📦 Caixa #{numero} — {len(caixa)} peça(s)")
        print(f"  {'─'*50}")
        for p in caixa:
            print(
                f"    ID {p['id']:>3} | {p['peso']:>6.1f}g | "
                f"{p['cor']:<8} | {p['comprimento']:>5.1f}cm"
            )

    # Mostra caixa em aberto, se houver peças
    if caixa_atual:
        print(f"\n  🔓 Caixa em aberto — {len(caixa_atual)}/{CAPACIDADE_CAIXA} peça(s)")
        print(f"  {'─'*50}")
        for p in caixa_atual:
            print(
                f"    ID {p['id']:>3} | {p['peso']:>6.1f}g | "
                f"{p['cor']:<8} | {p['comprimento']:>5.1f}cm"
            )


def gerar_relatorio_final() -> None:
    """Gera e exibe o relatório de produtividade da sessão."""
    total        = len(pecas_cadastradas)
    aprovadas    = [p for p in pecas_cadastradas if p["aprovada"]]
    reprovadas   = [p for p in pecas_cadastradas if not p["aprovada"]]
    taxa_aprovac = (len(aprovadas) / total * 100) if total > 0 else 0

    # Motivos de reprovação agrupados
    contagem_motivos: dict[str, int] = {}
    for p in reprovadas:
        for motivo in p["motivos"]:
            chave = motivo.split("(")[0].strip()
            contagem_motivos[chave] = contagem_motivos.get(chave, 0) + 1

    print(f"\n{'═'*55}")
    print("  RELATÓRIO FINAL DE PRODUTIVIDADE")
    print(f"{'═'*55}")
    print(f"  Total de peças cadastradas : {total}")
    print(f"  ✅ Aprovadas               : {len(aprovadas)}")
    print(f"  ❌ Reprovadas              : {len(reprovadas)}")
    print(f"  📊 Taxa de aprovação       : {taxa_aprovac:.1f}%")
    print(f"  📦 Caixas fechadas         : {len(caixas_fechadas)}")

    if caixa_atual:
        print(f"  🔓 Peças na caixa atual    : {len(caixa_atual)}/{CAPACIDADE_CAIXA}")

    if contagem_motivos:
        print(f"\n  {'─'*45}")
        print("  PRINCIPAIS CAUSAS DE REPROVAÇÃO:")
        for motivo, qtd in sorted(contagem_motivos.items(), key=lambda x: -x[1]):
            print(f"    • {motivo}: {qtd}x")

    # Estatísticas das peças aprovadas
    if aprovadas:
        pesos       = [p["peso"]        for p in aprovadas]
        comprimentos= [p["comprimento"] for p in aprovadas]
        print(f"\n  {'─'*45}")
        print("  ESTATÍSTICAS (peças aprovadas):")
        print(f"    Peso médio       : {sum(pesos)/len(pesos):.1f}g")
        print(f"    Comp. médio      : {sum(comprimentos)/len(comprimentos):.1f}cm")

    print(f"{'═'*55}")


# ═══════════════════════════════════════════════════════════════════
#  MENU PRINCIPAL
# ═══════════════════════════════════════════════════════════════════

def exibir_menu() -> None:
    """Exibe o menu principal do sistema."""
    aprovadas  = sum(1 for p in pecas_cadastradas if p["aprovada"])
    reprovadas = sum(1 for p in pecas_cadastradas if not p["aprovada"])

    print(f"\n{'═'*55}")
    print("  🏭  SISTEMA DE QUALIDADE INDUSTRIAL")
    print(f"{'═'*55}")
    print(f"  Peças: {len(pecas_cadastradas)} total | "
          f"✅ {aprovadas} aprovadas | ❌ {reprovadas} reprovadas")
    print(f"  Caixa atual: {len(caixa_atual)}/{CAPACIDADE_CAIXA} | "
          f"Caixas fechadas: {len(caixas_fechadas)}")
    print(f"{'─'*55}")
    print("  [1] Cadastrar nova peça")
    print("  [2] Listar peças aprovadas / reprovadas")
    print("  [3] Remover peça cadastrada")
    print("  [4] Listar caixas fechadas")
    print("  [5] Gerar relatório final")
    print("  [0] Sair")
    print(f"{'─'*55}")


def main() -> None:
    """Ponto de entrada do sistema."""
    print("\n  Bem-vindo ao Sistema de Gestão de Peças e Qualidade!")
    print(f"  Critérios: Peso {PESO_MINIMO_G}–{PESO_MAXIMO_G}g | "
          f"Cor Azul/Verde | Comp. {COMP_MINIMO_CM}–{COMP_MAXIMO_CM}cm")

    opcoes = {
        "1": cadastrar_peca,
        "2": listar_pecas,
        "3": remover_peca,
        "4": listar_caixas_fechadas,
        "5": gerar_relatorio_final,
    }

    while True:
        exibir_menu()
        escolha = input("  Opção: ").strip()

        if escolha == "0":
            print("\n  Encerrando o sistema. Até logo! 👋\n")
            break
        elif escolha in opcoes:
            opcoes[escolha]()
        else:
            print("\n  ⚠️  Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
