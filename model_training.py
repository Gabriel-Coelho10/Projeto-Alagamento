import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
import joblib # Biblioteca para salvar o modelo

# 1. CARREGAR OS DADOS
# Lendo o arquivo que você gerou com 60 casos de cada tipo
df = pd.read_excel('dados_alagamento_v2.xlsx')

# 2. DEFINIR ENTRADAS E SAÍDAS
# X são as perguntas (clima/maré), y é a resposta (alagou ou não)
X = df[['Chuva_mm', 'Duracao_horas', 'Dias_sem_chuva', 'Mare_metros']]
y = df['Alagou']

# 3. DIVIDIR EM TREINO E TESTE (80% / 20%)
# Ensinamos a máquina com 80% dos dados e guardamos 20% para testar se ela aprendeu
X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. TREINAR A IA (Árvore de Decisão)
# Criamos o objeto do modelo e usamos o .fit() para ele estudar os dados
modelo = DecisionTreeClassifier(random_state=42)
modelo.fit(X_treino, y_treino)

# 5. AVALIAR O DESEMPENHO
# Pedimos para a IA prever os 20% de dados que ela nunca viu
previsoes = modelo.predict(X_teste)
acuracia = accuracy_score(y_teste, previsoes)

print(f"--- Treinamento Concluído! ---")
print(f"Acurácia: {acuracia * 100:.2f}%")

# 6. SALVAR O "CÉREBRO" (MODELO)
# Isso cria um arquivo .pkl que o seu site (Flask) vai usar depois
joblib.dump(modelo, 'modelo_alagamento.pkl')
print("O modelo foi salvo como 'modelo_alagamento.pkl'")
