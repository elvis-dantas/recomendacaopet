# 🐾 Sistema de Recomendação de Produtos Personalizados para Pets com Inteligência Artificial

Este projeto tem como objetivo desenvolver um **sistema de recomendação inteligente** voltado ao mercado **PET**, utilizando **Machine Learning** com a biblioteca **Scikit-Surprise** para sugerir produtos e serviços personalizados conforme o perfil e comportamento dos clientes.

---

## 🎯 Objetivo

Desenvolver um **modelo de recomendação colaborativo** que forneça sugestões personalizadas de produtos e serviços PET, com base em dados históricos de compras e preferências dos usuários.  
O foco é aprimorar a **experiência de compra**, **fidelização de clientes** e **eficiência nas vendas**.

---

## 📚 Contexto

O crescimento do e-commerce impulsionou o uso de sistemas de recomendação, especialmente em grandes empresas como **Amazon** e **Netflix**.  
Entretanto, o **setor PET** ainda é pouco explorado nesse aspecto, oferecendo uma oportunidade de aplicar **Inteligência Artificial** para criar experiências mais personalizadas e eficazes no relacionamento com o cliente.

---

## ⚙️ Metodologia

1. **Levantamento teórico** sobre Inteligência Artificial, Machine Learning e sistemas de recomendação.  
2. **Estudo de algoritmos da biblioteca Scikit-Surprise**, com foco em métodos colaborativos (User-Based e Item-Based Filtering).  
3. **Coleta e tratamento de dados** de um dataset de produtos PET (compras e avaliações).  
4. **Treinamento de modelos de recomendação** utilizando técnicas de filtragem colaborativa e fatoração de matrizes.  
5. **Avaliação de desempenho** com métricas de predição e recomendação.  

---

## 🧠 Tecnologias Utilizadas

- **Python 3.12+**  
- **Pandas** – manipulação e limpeza de dados  
- **NumPy** – operações numéricas e matrizes  
- **Matplotlib / Seaborn** – visualização de dados  
- **Scikit-Surprise** – construção e avaliação de sistemas de recomendação  
- **Scikit-learn** – métricas e validação de modelos  
- **Jupyter Notebook / Google Colab** – ambiente de desenvolvimento  

---

## 🧩 Algoritmos de Recomendação

Os principais algoritmos da **Scikit-Surprise** utilizados neste projeto são:

- **SVD (Singular Value Decomposition)** – fatoração de matrizes para prever notas/avaliações faltantes.  
- **KNNBasic / KNNWithMeans** – filtragem colaborativa baseada em similaridade entre usuários ou itens.  
- **BaselineOnly** – modelo simples para comparação de baseline.  

Esses métodos permitem gerar recomendações precisas com base em padrões de comportamento e preferências compartilhadas entre usuários.

---

---

## 💻 Instalação e Execução

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/sistema-recomendacao-pets.git
   cd sistema-recomendacao-pets
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
📈 Avaliação dos Modelos

O desempenho dos modelos é avaliado com métricas quantitativas:

RMSE (Root Mean Squared Error)

MAE (Mean Absolute Error)

Precision@K / Recall@K – precisão e revocação das recomendações

Essas métricas indicam a qualidade das previsões e o grau de relevância das recomendações oferecidas pelo sistema.

📊 Resultados Esperados

Recomendação de produtos PET personalizados com alta acurácia.

Aumento da satisfação e fidelização dos clientes.

Aplicabilidade prática em e-commerce e pet shops virtuais.

👨‍💻 Autor

Elvis Felix Dantas
📘 Pós-Graduação em Data Science – FIPP (2025)
📧 [adicione seu e-mail profissional]
🔗 GitHub: github.com/seu-usuario

🏷️ Palavras-chave

Sistema de Recomendação Scikit-Surprise Filtragem Colaborativa Machine Learning Python Pandas Pets

## 🗂️ Estrutura do Projeto

