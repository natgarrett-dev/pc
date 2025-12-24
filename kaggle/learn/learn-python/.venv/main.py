# https://www.kaggle.com/code/yasminaasamyy/ai-impact-on-jobs-eda-visualization

import os
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

import warnings
warnings.filterwarnings('ignore')

# Pega o diretório onde este script (main.py) está localizado
ds = os.path.dirname(os.path.abspath(__file__))

# Junta o nome do arquivo ao diretório
caminho_arquivo = os.path.join(ds, 'AI_Impact_on_Jobs_2030.csv')

df = pd.read_csv(caminho_arquivo)
"""
df = pd.read_csv(caminho_arquivo)
print(df) # 3000 rows x 18 columns

# Todos os nomes das colunas
print(df.columns.tolist())

# Job_Title  
# Average_Salary
# Years_Experience
# Education_Level
# AI_Exposure_Index
# Tech_Growth_Factor
# Automation_Probability_2030
# Risk_Category
# Skill_1
# Skill_2
# Skill_3
# Skill_4
# Skill_5
# Skill_6
# Skill_7
# Skill_8
# Skill_9
# Skill_10

print(df.head()) # 5 rows x 18 columns = 5 'primeiros' registros
print(df.tail()) # 5 rows x 18 columns = 5 'ultimos' registros

print(df.sample(5)) # 5 rows x 18 columns = 5 registros aleatórios

print(df.size) # 54000 = 3000 rows * 18 columns
print(df.shape) # (3000, 18) = (rows, columns)
print(df.dtypes) # tipos de dados de cada coluna
"""
# resumo do DataFrame: print(df.info())
# contagem de valores nulos por coluna: print(df.isna().sum()) 
# 0 registros duplicados: df.duplicated().sum()
# estatísticas descritivas das colunas numéricas - count, mean, std, min, 25%, 50%, 75%, max: print(df.describe())

# average salary boxplot
plt.figure(figsize=(9, 5))
sns.boxplot(data=df["Average_Salary"], palette=["#628141"])
plt.title("Average Salary Boxplot", fontsize=16)
plt.xticks(rotation=90)
plt.show()

# average years of experience bloxplot
plt.figure(figsize=(9, 5))
sns.boxplot(data=df["Years_Experience"], palette=["#628141"])
plt.title("Years of Experience Boxplot", fontsize=16)
plt.xticks(rotation=90)
plt.show()