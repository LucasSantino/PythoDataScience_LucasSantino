# Descrição do Projeto
O S&M Analytics – Monitoramento Inteligente de Máquinas Industriais é uma aplicação desenvolvida em Python com Streamlit, que utiliza técnicas de análise de dados e aprendizado de máquina para monitorar o desempenho de máquinas industriais e identificar padrões de comportamento operacional.

# Objetivo
Desenvolver uma ferramenta interativa capaz de transformar dados operacionais em informações relevantes, auxiliando na identificação de padrões, na análise das condições dos equipamentos e na tomada de decisões relacionadas à manutenção industrial.

# Principais Funcionalidades
- Importação de bases de dados no formato CSV.
- Visualização dos dados originais e tratados.
- Tratamento de valores ausentes e conversão de variáveis numéricas.
- Apresentação de indicadores de desempenho (KPIs).
- Análise gráfica de produção, temperatura, corrente elétrica, vibração e status das máquinas.
- Agrupamento de máquinas com características operacionais semelhantes por meio do algoritmo K-Means.
- Comparação dos perfis operacionais e análise da distribuição de máquinas defeituosas e não defeituosas entre os agrupamentos.

# Análise de Dados e Aprendizado de Máquina
O projeto utiliza o algoritmo K-Means, uma técnica de aprendizado de máquina não supervisionado, para identificar grupos de máquinas com características operacionais semelhantes. O modelo considera quatro variáveis: produção, vibração, corrente elétrica e temperatura.

Antes do agrupamento, os dados são padronizados utilizando o StandardScaler, evitando que diferenças de escala influenciem os resultados. O status das máquinas não participa do treinamento, sendo utilizado posteriormente para analisar a distribuição de equipamentos defeituosos e não defeituosos em cada cluster.

# Tecnologias Utilizadas
- Python: linguagem de programação utilizada no desenvolvimento.
- Streamlit: criação da interface interativa.
- Pandas: manipulação e tratamento dos dados.
- Plotly: construção de gráficos interativos.
- Scikit-learn: implementação do K-Means e do StandardScaler.

# Aplicação na Indústria
O S&M Analytics demonstra como a análise de dados e o aprendizado de máquina podem ser aplicados ao ambiente industrial para identificar comportamentos semelhantes entre equipamentos, facilitar a interpretação de indicadores operacionais e auxiliar na identificação de possíveis condições de risco.

Os resultados podem apoiar o planejamento de ações de manutenção, contribuindo para uma gestão mais eficiente dos equipamentos e para o desenvolvimento de estratégias de manutenção preditiva.