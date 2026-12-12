## Descrição do Projeto

O S&M Analytics – Monitoramento Inteligente de Máquinas Industriais** é uma aplicação desenvolvida em Python com Streamlit, que utiliza técnicas de análise de dados e aprendizado de máquina para monitorar o desempenho de máquinas industriais e identificar padrões de comportamento operacional.

## Objetivo

Desenvolver uma ferramenta interativa capaz de transformar dados operacionais em informações relevantes, auxiliando na identificação de padrões, na análise das condições dos equipamentos e na tomada de decisões relacionadas à manutenção industrial.

## Principais Funcionalidades

- Importação de bases de dados no formato CSV.
- Visualização dos dados originais e tratados.
- Validação dos dados, conversão de variáveis numéricas e tratamento de valores ausentes.
- Apresentação de indicadores de desempenho (KPIs).
- Análise gráfica de produção, temperatura, corrente elétrica, vibração e status das máquinas.
- Agrupamento de máquinas com características operacionais semelhantes por meio do algoritmo K-Means.
- Comparação dos perfis operacionais e análise da distribuição de máquinas defeituosas e não defeituosas entre os agrupamentos.

**Observação sobre a base de dados:** A base fornecida para a atividade não apresentava valores ausentes. Portanto, não foi necessário remover ou preencher registros. O código mantém as verificações e os procedimentos de tratamento para garantir maior consistência na análise dos dados.

## Análise de Dados e Aprendizado de Máquina

O projeto utiliza o algoritmo K-Means, uma técnica de aprendizado de máquina não supervisionado, para identificar grupos de máquinas com características operacionais semelhantes. O modelo considera quatro variáveis: produção, vibração, corrente elétrica e temperatura.

Antes do agrupamento, os dados são padronizados utilizando o `StandardScaler`, evitando que diferenças de escala influenciem os resultados. O status das máquinas não participa do treinamento, sendo utilizado posteriormente para analisar a distribuição de equipamentos defeituosos e não defeituosos em cada cluster.

## Tecnologias Utilizadas

- **Python:** linguagem de programação utilizada no desenvolvimento.
- **Streamlit:** criação da interface interativa.
- **Pandas:** manipulação e tratamento dos dados.
- **Plotly:** construção de gráficos interativos.
- **Scikit-learn:** implementação do K-Means e do StandardScaler.

## Aplicação na Indústria

O S&M Analytics demonstra como a análise de dados e o aprendizado de máquina podem ser aplicados ao ambiente industrial para identificar comportamentos semelhantes entre equipamentos, facilitar a interpretação de indicadores operacionais e auxiliar na identificação de possíveis condições de risco.

Os resultados podem apoiar o planejamento de ações de manutenção, contribuindo para uma gestão mais eficiente dos equipamentos e para o desenvolvimento de estratégias de manutenção preditiva.


# 5. Análise e Interpretação dos Resultados
**1. Qual cluster apresenta a maior concentração de máquinas defeituosas?**

R: O Cluster 0 apresenta a maior concentração de máquinas defeituosas em K = 3, reunindo 24 equipamentos classificados como defeituosos.

**2. Quais características operacionais são predominantes nesse grupo?**

R: O grupo apresenta produção média de 796,23 unidades, vibração de 2,74 mm/s, corrente elétrica de 15,33 A e temperatura média de 59,06 °C.

**3. Existem máquinas não defeituosas com comportamento semelhante ao das máquinas defeituosas? Justifiquem.**

R: Sim. Nos resultados com K = 2, K = 3 e K = 6, máquinas defeituosas e não defeituosas aparecem nos mesmos agrupamentos, indicando que alguns equipamentos apresentam características operacionais semelhantes, mesmo possuindo classificações diferentes de status.

**4. Alterar o número de clusters melhora a interpretação dos dados? Comparem os resultados para K = 2, K = 3 e K = 4.**

R: Sim. Com K = 2, as máquinas defeituosas ficam distribuídas em dois grupos. Com K = 3, 24 máquinas defeituosas ficam concentradas em um único cluster, facilitando sua identificação. Já com K = 4, os defeitos ficam mais distribuídos, permitindo uma análise mais detalhada. Portanto, K = 3 oferece uma interpretação mais clara dos defeitos.

**5. Como os agrupamentos obtidos podem auxiliar a empresa na elaboração de uma estratégia de manutenção preditiva?**

R: Os agrupamentos permitem identificar máquinas com comportamentos operacionais semelhantes e possíveis sinais de falhas. Assim, a empresa pode priorizar inspeções e manutenções nos equipamentos com vibração, corrente e temperatura elevadas, reduzindo falhas inesperadas, custos e paradas na produção.