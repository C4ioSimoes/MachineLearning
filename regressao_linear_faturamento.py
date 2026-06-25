import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# ============================================================
#  REGRESSÃO LINEAR — Previsão de Faturamento Mensal
#  com base na Quantidade de Produtos Vendidos
# ============================================================

# 1. Dados históricos (simulando uma planilha real)
# ----------------------------------------------------------
dados = {
    'Produtos_Vendidos': [120, 250, 380, 470, 560, 640, 730, 850, 920, 1050, 1180, 1300],
    'Faturamento_R$':    [9800, 21500, 30200, 39800, 48500, 55200, 63700, 74800, 82100, 93400, 105600, 117000]
}

planilha = pd.DataFrame(dados)

print("=" * 55)
print("       📊  DADOS HISTÓRICOS DE VENDAS")
print("=" * 55)
print(planilha.to_string(index=False))
print()

# 2. Separando variáveis independente (X) e dependente (y)
# ----------------------------------------------------------
X = planilha[['Produtos_Vendidos']]   # causa  → quantidade vendida
y = planilha['Faturamento_R$']        # efeito → faturamento

# 3. Criando e treinando o modelo de Regressão Linear
# ----------------------------------------------------------
modelo = LinearRegression()
modelo.fit(X, y)

# Coeficientes do modelo: y = a·x + b
coeficiente_angular  = modelo.coef_[0]        # "a" (inclinação)
coeficiente_linear   = modelo.intercept_       # "b" (intercepto)
r_quadrado           = modelo.score(X, y)      # R² — qualidade do modelo

print("=" * 55)
print("       🔍  RESULTADOS DO MODELO")
print("=" * 55)
print(f"  Equação da reta: Faturamento = {coeficiente_angular:.2f} × Produtos + ({coeficiente_linear:.2f})")
print(f"  Coeficiente angular (a):  {coeficiente_angular:.2f}")
print(f"  Intercepto (b):          {coeficiente_linear:.2f}")
print(f"  R² (precisão):           {r_quadrado:.4f}  ({r_quadrado*100:.2f}%)")
print()

# 4. Previsão para os dados existentes (linha de tendência)
# ----------------------------------------------------------
faturamento_previsto = modelo.predict(X)

# 5. Previsão para novos valores informados pelo usuário
# ----------------------------------------------------------
print("=" * 55)
print("       🚀  PREVISÃO DE FATURAMENTO")
print("=" * 55)

# Valores de exemplo para previsão
valores_prever = [200, 500, 800, 1000, 1500, 2000]

print(f"\n  {'Produtos Vendidos':>18} │ {'Faturamento Previsto':>22}")
print(f"  {'─'*18}─┼─{'─'*22}")

previsoes = {}
for qtd in valores_prever:
    prev = modelo.predict(pd.DataFrame({'Produtos_Vendidos': [qtd]}))[0]
    previsoes[qtd] = prev
    print(f"  {qtd:>18,} │ R$ {prev:>18,.2f}")

# 6. Entrada interativa do usuário
# ----------------------------------------------------------
print("\n" + "=" * 55)
print("  Digite a quantidade de produtos para prever")
print("  o faturamento (ou 'sair' para encerrar):")
print("=" * 55)

quantidades_usuario = []
previsoes_usuario   = []

def mostrar_tabela_previsoes():
    """Exibe a tabela atualizada com TODAS as previsões do usuário."""
    print(f"\n  {'─'*55}")
    print(f"  📋  SUAS PREVISÕES ATUALIZADAS")
    print(f"  {'─'*55}")
    print(f"  {'#':>4}  {'Produtos Vendidos':>18} │ {'Faturamento Previsto':>22}")
    print(f"  {'─'*4}──{'─'*18}─┼─{'─'*22}")
    for i, (q, p) in enumerate(zip(quantidades_usuario, previsoes_usuario), 1):
        print(f"  {i:>4}  {q:>18,} │ R$ {p:>18,.2f}")
    print(f"  {'─'*55}")

try:
    while True:
        entrada = input("\n  → Quantidade de produtos: ").strip()
        if entrada.lower() in ('sair', 'exit', 'q', ''):
            break
        try:
            qtd = int(entrada)
            if qtd < 0:
                print("  ⚠ Por favor, insira um valor positivo.")
                continue
            prev = modelo.predict(pd.DataFrame({'Produtos_Vendidos': [qtd]}))[0]
            quantidades_usuario.append(qtd)
            previsoes_usuario.append(prev)
            print(f"  ✅ Para {qtd:,} produtos → Faturamento previsto: R$ {prev:,.2f}")
            mostrar_tabela_previsoes()
        except ValueError:
            print("  ⚠ Entrada inválida. Digite um número inteiro.")
except KeyboardInterrupt:
    print("\n\n  👋 Saindo... (Ctrl+C detectado)")

# 7. Gráfico de visualização
# ----------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6))

# Pontos reais
ax.scatter(X, y, color='#2196F3', s=100, zorder=5,
           edgecolors='white', linewidths=1.5, label='Dados Reais')

# Linha de regressão
x_linha = np.linspace(0, max(X['Produtos_Vendidos']) * 1.3, 300)
y_linha = modelo.predict(pd.DataFrame({'Produtos_Vendidos': x_linha}))
ax.plot(x_linha, y_linha, color='#FF5722', linewidth=2.5,
        linestyle='--', label=f'Regressão Linear (R²={r_quadrado:.4f})')

# Previsões do usuário (se houver)
if quantidades_usuario:
    ax.scatter(quantidades_usuario, previsoes_usuario,
               color='#4CAF50', s=140, zorder=6, marker='D',
               edgecolors='white', linewidths=1.5,
               label='Suas Previsões')

# Estilo do gráfico
ax.set_xlabel('Produtos Vendidos (unidades)', fontsize=13, labelpad=10)
ax.set_ylabel('Faturamento (R$)', fontsize=13, labelpad=10)
ax.set_title('Previsão de Faturamento Mensal\nvia Regressão Linear',
             fontsize=16, fontweight='bold', pad=15)

ax.legend(fontsize=11, loc='upper left', framealpha=0.9)
ax.grid(True, alpha=0.3, linestyle='--')
ax.set_facecolor('#FAFAFA')
fig.patch.set_facecolor('#FAFAFA')

# Formatação dos eixos
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'R$ {x:,.0f}'))
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{x:,.0f}'))

plt.tight_layout()
plt.savefig('/home/derp/Área de trabalho/Projetos/grafico_regressao.png', dpi=150, bbox_inches='tight')
print("\n  📈 Gráfico salvo como 'grafico_regressao.png'")
plt.show()

print("\n  ✅ Programa finalizado com sucesso!")
