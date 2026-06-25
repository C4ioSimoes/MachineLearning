# 🧠 ML Dashboard — Regressão Linear

> Previsão de **Faturamento Mensal** com base na quantidade de produtos vendidos, usando **Regressão Linear** com Python.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.8-F7931E?logo=scikit-learn&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)
![License](https://img.shields.io/badge/Licença-MIT-green)

---

## 📋 Sobre o Projeto

Este projeto aplica **Machine Learning** (Regressão Linear) para prever o faturamento mensal de uma empresa com base no histórico de vendas. Inclui:

- **Dashboard Web** interativo com gráfico, tabela e simulador de previsões
- **Script Python** para análise via terminal com gráficos matplotlib
- Modelo treinado com **R² = 99.92%** de precisão

### 🛠️ Tecnologias Utilizadas

| Tecnologia | Função |
|------------|--------|
| **Python 3.12** | Linguagem principal |
| **pandas** | Manipulação de dados |
| **scikit-learn** | Modelo de Regressão Linear |
| **matplotlib** | Geração de gráficos |
| **NumPy** | Operações numéricas |
| **Flask** | Dashboard web interativo |

---

## 🚀 Como Rodar o Projeto

### Pré-requisitos

- **Python 3.10+** instalado ([download aqui](https://www.python.org/downloads/))
- **Git** instalado ([download aqui](https://git-scm.com/downloads))

### Passo 1 — Clonar o repositório

```bash
git clone https://github.com/C4ioSimoes/MachineLearning.git
cd MachineLearning
```

### Passo 2 — Criar o ambiente virtual

```bash
python3 -m venv venv
```

### Passo 3 — Ativar o ambiente virtual

**Linux / macOS:**
```bash
source venv/bin/activate
```

**Windows (CMD):**
```cmd
venv\Scripts\activate
```

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

> ✅ Você verá `(venv)` no início da linha do terminal quando estiver ativado.

### Passo 4 — Instalar as dependências

```bash
pip install -r requirements.txt
```

### Passo 5 — Rodar o Dashboard Web

```bash
python app.py
```

Abra o navegador e acesse:

```
http://localhost:5000
```

🎉 **Pronto!** O dashboard estará rodando com o gráfico, tabela de dados e simulador de previsões.

---

## 🖥️ Modo Terminal (alternativo)

Se preferir rodar direto no terminal sem o dashboard web:

```bash
python regressao_linear_faturamento.py
```

O script exibe os dados, resultados do modelo e permite fazer previsões interativas digitando a quantidade de produtos. Ao final, gera um gráfico PNG.

---

## 📊 Como Funciona

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────────┐
│  1. DADOS       │     │  2. TREINAMENTO  │     │  3. PREVISÃO        │
│                 │────▶│                  │────▶│                     │
│  Histórico de   │     │  Regressão       │     │  Informe a qtd de   │
│  vendas ×       │     │  Linear (y=ax+b) │     │  produtos e receba  │
│  faturamento    │     │  R² = 99.92%     │     │  o faturamento      │
└─────────────────┘     └──────────────────┘     └─────────────────────┘
```

### Equação do Modelo

```
Faturamento = 91.49 × Produtos Vendidos + (-2621.36)
```

### Exemplos de Previsão

| Produtos Vendidos | Faturamento Previsto |
|------------------:|---------------------:|
| 200 | R$ 15.675,83 |
| 500 | R$ 43.121,62 |
| 800 | R$ 70.567,40 |
| 1.000 | R$ 88.864,60 |
| 1.500 | R$ 134.607,58 |
| 2.000 | R$ 180.350,56 |

---

## 📁 Estrutura do Projeto

```
MachineLearning/
├── app.py                              # Dashboard web (Flask)
├── regressao_linear_faturamento.py     # Script terminal
├── requirements.txt                    # Dependências do projeto
├── .gitignore                          # Arquivos ignorados pelo Git
├── README.md                           # Este arquivo
├── templates/
│   └── index.html                      # Página do dashboard
└── static/
    └── css/
        └── style.css                   # Estilos do dashboard
```

---

## 💡 Funcionalidades do Dashboard

- **📈 KPI Cards** — Precisão (R²), coeficiente angular, intercepto e equação
- **📊 Gráfico** — Visualização dos dados reais + linha de regressão
- **🚀 Simulador** — Insira qualquer quantidade e veja a previsão instantânea
- **🗂️ Tabela ao Vivo** — Cada previsão aparece na tabela em tempo real com badge "Previsão"
- **📱 Responsivo** — Funciona em desktop e mobile

---

## 📝 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar e modificar.
