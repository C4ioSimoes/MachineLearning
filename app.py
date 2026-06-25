"""
Dashboard Web — Regressão Linear: Previsão de Faturamento
Rode com: python app.py   →   acesse http://localhost:5000
"""

import io
import base64
import json

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')                       # renderiza sem abrir janela
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from flask import Flask, render_template, request, jsonify

# ── App ──────────────────────────────────────────────────────
app = Flask(__name__)

# ── Dados & Modelo (carrega uma vez) ─────────────────────────
DADOS = {
    'Produtos_Vendidos': [120, 250, 380, 470, 560, 640, 730, 850, 920, 1050, 1180, 1300],
    'Faturamento_R$':    [9800, 21500, 30200, 39800, 48500, 55200, 63700, 74800, 82100, 93400, 105600, 117000],
}

planilha = pd.DataFrame(DADOS)
X = planilha[['Produtos_Vendidos']]
y = planilha['Faturamento_R$']

modelo = LinearRegression()
modelo.fit(X, y)

coef_angular  = float(modelo.coef_[0])
coef_linear   = float(modelo.intercept_)
r2            = float(modelo.score(X, y))


def gerar_grafico_base64():
    """Gera o gráfico de regressão e devolve como string base64 (PNG)."""
    fig, ax = plt.subplots(figsize=(10, 6))

    # Pontos reais
    ax.scatter(X, y, color='#6C63FF', s=110, zorder=5,
               edgecolors='white', linewidths=1.5, label='Dados Reais')

    # Linha de regressão
    x_linha = np.linspace(0, max(X['Produtos_Vendidos']) * 1.3, 300)
    y_linha = modelo.predict(pd.DataFrame({'Produtos_Vendidos': x_linha}))
    ax.plot(x_linha, y_linha, color='#FF6B6B', linewidth=2.5,
            linestyle='--', label=f'Regressão Linear (R²={r2:.4f})')

    ax.set_xlabel('Produtos Vendidos (unidades)', fontsize=13, labelpad=10)
    ax.set_ylabel('Faturamento (R$)', fontsize=13, labelpad=10)
    ax.set_title('Previsão de Faturamento Mensal\nvia Regressão Linear',
                 fontsize=16, fontweight='bold', pad=15)

    ax.legend(fontsize=11, loc='upper left', framealpha=0.9)
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.set_facecolor('#0D1117')
    fig.patch.set_facecolor('#0D1117')

    # Cores do texto / eixos para tema escuro
    ax.title.set_color('#E6EDF3')
    ax.xaxis.label.set_color('#8B949E')
    ax.yaxis.label.set_color('#8B949E')
    ax.tick_params(colors='#8B949E')
    for spine in ax.spines.values():
        spine.set_color('#30363D')
    ax.legend(fontsize=11, loc='upper left', framealpha=0.85,
              facecolor='#161B22', edgecolor='#30363D', labelcolor='#E6EDF3')

    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f'R$ {v:,.0f}'))
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f'{v:,.0f}'))

    plt.tight_layout()

    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=150, bbox_inches='tight',
                facecolor=fig.get_facecolor())
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode('utf-8')


# ── Rotas ────────────────────────────────────────────────────
@app.route('/')
def index():
    grafico_b64 = gerar_grafico_base64()

    tabela = [
        {'produtos': int(p), 'faturamento': int(f)}
        for p, f in zip(DADOS['Produtos_Vendidos'], DADOS['Faturamento_R$'])
    ]

    return render_template(
        'index.html',
        tabela=tabela,
        coef_angular=coef_angular,
        coef_linear=coef_linear,
        r2=r2,
        grafico_b64=grafico_b64,
    )


@app.route('/prever', methods=['POST'])
def prever():
    """Recebe JSON {"quantidade": 500} e devolve a previsão."""
    dados = request.get_json(force=True)
    qtd   = int(dados.get('quantidade', 0))

    if qtd < 0:
        return jsonify(error='Quantidade deve ser positiva'), 400

    prev = modelo.predict(pd.DataFrame({'Produtos_Vendidos': [qtd]}))[0]
    return jsonify(quantidade=qtd, faturamento=round(prev, 2))


# ── Run ──────────────────────────────────────────────────────
if __name__ == '__main__':
    print('\n  🚀  Dashboard rodando em  http://localhost:5000\n')
    app.run(debug=True, port=5000)
