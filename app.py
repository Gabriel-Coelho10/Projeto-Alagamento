from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Carrega o modelo treinado (certifique-se que o nome do arquivo está correto)
model = joblib.load('modelo_alagamento.pkl')

@app.route('/')
def home():
    return render_template('index.html', previsao=None)

@app.route('/predict', methods=['POST'])
def predict():
    # Coleta os dados do formulário HTML
    try:
        data = {
            'Chuva_mm': [float(request.form['chuva'])],
            'Duracao_horas': [float(request.form['duracao'])],
            'Dias_sem_chuva': [float(request.form['dias_secos'])],
            'Mare_metros': [float(request.form['mare'])]
        }
        
        # Converte para DataFrame para manter os nomes das colunas iguais ao treino
        df_input = pd.DataFrame(data)
        
        # Faz a previsão
        resultado = model.predict(df_input)[0]
        
        return render_template('index.html', previsao=resultado)
    except:
        return "Erro ao processar os dados. Verifique se preencheu tudo corretamente."

if __name__ == "__main__":
    app.run(debug=True)