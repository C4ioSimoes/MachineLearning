import pandas as pd
# pyrefly: ignore [missing-import]
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# 1. Simulando a importação de uma planilha (como se fosse um arquivo .csv ou .xlsx)
dados = {
    'Produtos_Vendidos': [10, 20, 30, 40, 50],
    'Faturamento': [980, 2050, 2900, 4100, 4950] # Repare que os valores não são exatos!
}
planilha = pd.DataFrame(dados)

# 2. Separando quem é a causa (X) e quem é o efeito (y)
X = planilha[['Produtos_Vendidos']]
y = planilha['Faturamento']

# 3. Criando e treinando o modelo com esses dados "bagunçados" do mundo real
modelo = LinearRegression()
modelo.fit(X, y)

# 4. Pedindo para o modelo prever o faturamento para os mesmos pontos, 
# para podermos desenhar a linha de tendência
faturamento_previsto = modelo.predict(X)