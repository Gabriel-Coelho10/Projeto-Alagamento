import pandas as pd
from sklearn.metrics import accuracy_score
import joblib

# 1. "Descongelar" o cérebro da IA
modelo = joblib.load('modelo_alagamento.pkl')

# 2. Carregar suas 6 linhas reais
df_real = pd.read_excel('dados_reais.xlsx')

# 3. Separar apenas as colunas de dados (X)
# Certifique-se que os nomes das colunas são iguais aos que usamos no treino
X_real = df_real[['Chuva_mm', 'Duracao_horas', 'Dias_sem_chuva', 'Mare_metros']]
y_real = df_real['Alagou']

# 4. PEDIR A PREVISÃO (O teste de fogo)
previsoes = modelo.predict(X_real)
acuracy = accuracy_score(y_real,previsoes)


# 5. Comparar o que a IA achou com o que aconteceu de verdade
df_real['Previsao_IA'] = previsoes

print("--- Resultado do Teste Real ---")
print(df_real[['Chuva_mm', 'Mare_metros', 'Alagou', 'Previsao_IA']])
print(f"Acurácia: {acuracy * 100:.2f}%")
