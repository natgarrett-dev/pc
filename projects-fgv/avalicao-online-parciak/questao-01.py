import matplotlib.pyplot as plt
import pandas as pd

# Dados extraídos da tabela
data = {
    'Horário': ['8h', '10h', '12h', '14h', '16h', '18h', '20h'],
    'Número de Usuários': [120, 150, 180, 200, 170, 140, 130]
}

# Criando um DataFrame
df = pd.DataFrame(data)

# Criando o gráfico
plt.figure(figsize=(10, 6))
plt.plot(df['Horário'], df['Número de Usuários'], marker='o', linestyle='-', color='#007acc', linewidth=2)

# Adicionando títulos e rótulos
plt.title('Variação do Número de Usuários ao Longo do Dia', fontsize=16)
plt.xlabel('Horário', fontsize=12)
plt.ylabel('Número de Usuários', fontsize=12)

# Adicionando uma grade para facilitar a leitura
plt.grid(True, linestyle='--', alpha=0.7)

# Destacando o ponto de pico (14h, 200 usuários)
pico_index = df['Número de Usuários'].idxmax()
pico_horario = df.loc[pico_index, 'Horário']
pico_usuarios = df.loc[pico_index, 'Número de Usuários']

plt.annotate(f'Pico: {pico_usuarios}', 
             xy=(pico_horario, pico_usuarios), 
             xytext=(pico_horario, pico_usuarios + 10),
             arrowprops=dict(facecolor='red', shrink=0.05),
             ha='center', fontsize=10, color='red')

# Exibindo o gráfico
plt.tight_layout()
plt.show()