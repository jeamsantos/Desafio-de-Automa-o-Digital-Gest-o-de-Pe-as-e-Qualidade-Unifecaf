🏭 Sistema de Automação Industrial — Gestão de Peças e Qualidade
Sistema em Python que substitui a inspeção manual de uma linha de montagem por lógica automatizada de validação de critérios de qualidade, gerenciamento de caixas e geração de relatórios de produtividade.

📋 Requisitos

Python 3.10+ (nenhuma biblioteca externa necessária — somente stdlib)


🚀 Como rodar
bash# Clone o repositório
git clone https://github.com/seu-usuario/sistema-qualidade-industrial.git
cd sistema-qualidade-industrial

# Execute o programa
python main.py

🎯 Regras de Negócio
CritérioValor aceitoPeso95 g – 105 gCorAzul ou VerdeComprimento10 cm – 20 cmCapacidade/caixa10 peças aprovadas
Uma peça é aprovada somente se atender todos os três critérios simultaneamente.
Ao atingir 10 peças aprovadas, a caixa atual é fechada automaticamente e uma nova é iniciada.

🖥️ Menu do Sistema
[1] Cadastrar nova peça
[2] Listar peças aprovadas / reprovadas
[3] Remover peça cadastrada
[4] Listar caixas fechadas
[5] Gerar relatório final
[0] Sair

📥 Exemplos de Inputs / Outputs
Cadastrar peça aprovada
  Peso (g)         : 100
  Cor              : Azul
  Comprimento (cm) : 15

  ✅ Peça #1 APROVADA e adicionada à caixa atual.
Cadastrar peça reprovada (múltiplos critérios)
  Peso (g)         : 80
  Cor              : Vermelho
  Comprimento (cm) : 25

  ❌ Peça #2 REPROVADA:
     • Peso fora do intervalo (80.0g | permitido: 95.0–105.0g)
     • Cor inválida ('Vermelho' | aceitas: Azul, Verde)
     • Comprimento fora do intervalo (25.0cm | permitido: 10.0–20.0cm)
Caixa fechada automaticamente
  📦  Caixa #1 FECHADA com 10 peça(s).
Relatório final (exemplo)
═══════════════════════════════════════════════════════
  RELATÓRIO FINAL DE PRODUTIVIDADE
═══════════════════════════════════════════════════════
  Total de peças cadastradas : 15
  ✅ Aprovadas               : 11
  ❌ Reprovadas              : 4
  📊 Taxa de aprovação       : 73.3%
  📦 Caixas fechadas         : 1
  🔓 Peças na caixa atual    : 1/10

  ─────────────────────────────────────────────
  PRINCIPAIS CAUSAS DE REPROVAÇÃO:
    • Peso fora do intervalo: 2x
    • Cor inválida: 2x

  ─────────────────────────────────────────────
  ESTATÍSTICAS (peças aprovadas):
    Peso médio       : 100.4g
    Comp. médio      : 14.8cm
═══════════════════════════════════════════════════════

🗂️ Estrutura do Projeto
sistema-qualidade-industrial/
├── main.py        # Código principal do sistema
└── README.md      # Documentação

🔒 Regras adicionais

Peças em caixas fechadas não podem ser removidas (integridade do lote).
Peças reprovadas não entram em caixas.
O menu exibe um painel de status atualizado a cada interação.
