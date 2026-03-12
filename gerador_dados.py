import pandas as pd
import numpy as np

# 1. Suas 6 linhas reais (O que aconteceu de verdade)
dados_reais = {
    'Chuva_mm': [18.0, 2.4, 14.6, 23.2, 37.6, 24.6],
    'Duracao_horas': [4.5, 1.0, 1.5, 1.0, 2.5, 4.5],
    'Dias_sem_chuva': [0, 0, 1, 4, 0, 1],
    'Mare_metros': [0.30, 1.20, 0.90, 1.20, 0.87, 0.55],
    'Alagou': [1, 1, 1, 1, 0, 0]
}
df_real = pd.DataFrame(dados_reais)

# 2. Vamos repetir essas linhas 10 vezes para a IA "decorar" que isso é real
df_real_turbinado = pd.concat([df_real] * 10)

# 3. Gerar dados sintéticos que NÃO entrem em conflito com os reais
# (Maré muito baixa ou Chuva muito alta)
n = 60
df_sintetico = pd.DataFrame({
    'Chuva_mm': np.round(np.random.uniform(0, 50, n), 1),
    'Duracao_horas': np.round(np.random.uniform(0.5, 4, n), 1),
    'Dias_sem_chuva': np.random.randint(0, 7, n),
    'Mare_metros': np.round(np.random.uniform(0.1, 1.3, n), 2)
})

# Lógica simples para os sintéticos não confundirem a IA
df_sintetico['Alagou'] = df_sintetico.apply(lambda r: 1 if r['Mare_metros'] > 1.0 or r['Chuva_mm'] > 45 else 0, axis=1)

# 4. Juntar tudo e salvar
df_final = pd.concat([df_real_turbinado, df_sintetico]).sample(frac=1).reset_index(drop=True)
df_final.to_excel('dados_alagamento_v2.xlsx', index=False)
print("Novo arquivo gerado com os dados reais incluídos!")