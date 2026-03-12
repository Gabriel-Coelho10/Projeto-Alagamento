# ⛈️ Projeto Alerta Morais e Silva: Previsão de Alagamentos com ML

Este projeto utiliza Inteligência Artificial para prever o risco de alagamentos na Rua Morais e Silva (Rio de Janeiro), cruzando dados meteorológicos e geográficos.

## 💡 A Ideia do Projeto
A motivação deste trabalho surgiu ao observar grandes desastres naturais, como os ocorridos recentemente em Juiz de Fora e outras regiões do país. Diante da dificuldade técnica de prever catástrofes em escala global, decidi trazer a tecnologia para a minha realidade imediata. 

O objetivo é ajudar a comunidade local (vizinhos e frequentadores da rua) a tomarem decisões preventivas, protegendo seus bens e compromissos ao entenderem quando a combinação de chuva e maré se torna crítica para a região de São Cristóvão.

## 🛠️ Como funciona?
O sistema utiliza um modelo de **Machine Learning (Árvore de Decisão)** treinado com dados históricos. Ele analisa quatro variáveis principais:
1. **Volume de Chuva (mm):** Acumulado registrado.
2. **Duração (horas):** Tempo de persistência da chuva.
3. **Saturação do Solo:** Dias decorridos desde a última chuva.
4. **Nível da Maré (m):** Fator determinante para o escoamento na região.

## 💻 Tecnologias
- **Linguagem:** Python
- **Backend:** Flask
- **Machine Learning:** Scikit-Learn (DecisionTreeClassifier)
- **Data Handling:** Pandas & Openpyxl
- **Frontend:** HTML5 e CSS3 (com animações dinâmicas)

## 🚀 Como rodar na sua máquina
1. Clone o repositório.
2. Instale as dependências:
   ```bash
   pip install flask pandas scikit-learn joblib openpyxl
