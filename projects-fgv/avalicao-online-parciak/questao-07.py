import matplotlib.pyplot as plt

# Dados extraídos da tabela
sessoes = ['Sessão 1', 'Sessão 2', 'Sessão 3', 'Sessão 4', 'Sessão 5']
chrome = [2.1, 2.0, 1.9, 2.2, 2.0]
firefox = [1.8, 1.7, 1.9, 1.8, 1.9]
safari = [2.3, 2.4, 2.5, 2.2, 2.3]

# Criando o gráfico
plt.figure(figsize=(10, 6))

# Plotando as linhas
plt.plot(sessoes, chrome, marker='o', label='Chrome', color='#4285F4', linestyle='-')
plt.plot(sessoes, firefox, marker='s', label='Firefox', color='#FF7139', linestyle='--')
plt.plot(sessoes, safari, marker='^', label='Safari', color='#00ACED', linestyle='-.')

# Configurações do gráfico
plt.title('Desempenho de Carregamento por Navegador', fontsize=14)
plt.xlabel('Sessões de Teste', fontsize=12)
plt.ylabel('Tempo (segundos)', fontsize=12)
plt.legend()
plt.grid(True, alpha=0.3)
plt.ylim(1.5, 2.6) # Ajuste para melhor visualização das diferenças

# Exibir
plt.show()