"""
Script to create sample Excel file with Portuguese columns for testing
"""
import pandas as pd
import os

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)

# Sample data with Portuguese column names
data = {
    'Area': ['Tecnologia', 'Tecnologia', 'Tecnologia', 'Negócios', 'Negócios', 'Negócios', 'Educação', 'Educação', 'Educação'],
    'Questao': ['O que é Python?', 'O que é Python?', 'O que é Python?', 'Como gerenciar projetos?', 'Como gerenciar projetos?', 'Como gerenciar projetos?', 'Quais são os métodos de aprendizado?', 'Quais são os métodos de aprendizado?', 'Quais são os métodos de aprendizado?'],
    'Questao Abreviada': ['Python', 'Python', 'Python', 'Gestão Projetos', 'Gestão Projetos', 'Gestão Projetos', 'Métodos Aprendizado', 'Métodos Aprendizado', 'Métodos Aprendizado'],
    'Item Verificacao': ['Linguagem de Programação', 'Linguagem de Programação', 'Linguagem de Programação', 'Gerenciamento de Projetos', 'Gerenciamento de Projetos', 'Gerenciamento de Projetos', 'Aprendizado Ativo', 'Aprendizado Ativo', 'Aprendizado Ativo'],
    'Item Verificacao Abreviada': ['Prog Lang', 'Prog Lang', 'Prog Lang', 'Proj Mgmt', 'Proj Mgmt', 'Proj Mgmt', 'Active Learn', 'Active Learn', 'Active Learn'],
    'Questao Auxiliar': ['Aprender conceitos básicos do Python', 'Praticar exercícios de codificação', 'Construir um projeto', 'Criar plano do projeto', 'Atribuir membros da equipe', 'Acompanhar progresso', 'Fazer anotações', 'Praticar problemas', 'Ensinar outros']
}

# Create DataFrame
df = pd.DataFrame(data)

# Save to Excel
df.to_excel('data/input.xlsx', index=False)
print("Sample Excel file created successfully at data/input.xlsx")
print(f"Created {len(df)} rows of sample data")
print("\nColumn structure:")
for col in df.columns:
    print(f"  - {col}")

