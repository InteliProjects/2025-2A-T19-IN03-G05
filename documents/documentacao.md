v# Documentação Modelo Preditivo - Inteli

## Freta AI

### Aditivados

#### Caio Mota, Luiz Oliveira, Raphael Fischer, Richard Alves, Tobias Viana e Wendel Feitosa.

## Sumário

[1. Introdução](#c1)

[2. Objetivos e Justificativa](#c2)

[3. Metodologia](#c3)

[4. Desenvolvimento e Resultados](#c4)

[5. Conclusões e Recomendações](#c5)

[6. Referências](#c6)

[Anexos](#attachments)

## <a name="c1"></a>1. Introdução

A Atvos Agroindustrial Participações S.A é uma empresa brasileira de grande porte fundada em 2007, atuando especificamente no setor de bioenergia. Geograficamente, a empresa concentra suas operações em quatro estados brasileiros - São Paulo, Goiás, Mato Grosso e Mato Grosso do Sul, organizados em três polos industriais estratégicos. Essa localização permite à Atvos aproveitar as principais regiões produtoras de cana-de-açúcar do país. [[1] (ATVOS, 2025)](https://atvos.com/a-empresa/sobre-a-empresa/).

A área de atuação da empresa abrange a produção e comercialização de três produtos principais: etanol, açúcar VHP e energia elétrica, todos derivados da cana-de-açúcar como matéria-prima base. Quanto ao seu posicionamento no mercado nacional, a Atvos se estabelece como a segunda maior produtora de etanol do Brasil e uma das principais emissoras de Créditos de Descarbonização (CBIOs), consolidando sua relevância no cenário de biocombustíveis e energia renovável [[2] (UNICA, 2021)](https://unica.com.br/noticias/atvos-emissao-de-cbios/).

O porte da organização fica evidente em sua capacidade produtiva: a empresa pode abastecer mais de 60 milhões de veículos compactos com etanol renovável, produzir açúcar suficiente para milhões de consumidores e gerar energia elétrica capaz de atender às necessidades de mais de 20 milhões de pessoas.

No entanto, essa operação de grande escala enfrenta um desafio logístico significativo. A empresa depende constantemente da contratação de fretes inbound para transporte rodoviário de insumos essenciais às suas operações. O problema reside nas variações sazonais da oferta e demanda de transportadores, que geram oscilações imprevisíveis nos preços dos fretes ao longo do ano. Essa instabilidade impacta diretamente nos custos operacionais finais e compromete a capacidade de planejamento estratégico, dificultando decisões antecipadas para contratações mais vantajosas e otimização dos estoques nas usinas e fazendas da empresa.

## <a name="c2"></a>2. Objetivos e Justificativa

### 2.1 Objetivos

### Objetivo Geral
Desenvolver e operacionalizar uma solução preditiva capaz de estimar, com alto grau de acurácia e confiabilidade, o **valor do frete inbound** da Atvos, reduzindo erros de precificação, acelerando a tomada de decisão e permitindo maior previsibilidade e eficiência operacional na cadeia logística.

### Objetivos Específicos
- **Prever o custo do frete** a partir das características da operação (origem, destino, distância, tipo de carga, peso, horário, etc.) com métricas de erro aceitáveis definidas com o negócio (ex.: MAE alvo em R$; R² mínimo).
- **Fornecer intervalos de confiança** (estimativa mínima e máxima) para cada previsão, permitindo avaliação de risco na negociação.
- **Permitir upload e integração contínua de novos dados** (CSV, Excel, APIs TMS) para re-treinamento e melhoria contínua do modelo.
- **Disponibilizar interface de usuário (front-end)** onde usuários operacionais possam: gerar previsões pontuais, submeter lotes de dados para análise, visualizar dashboards de tendências e identificar janelas temporais com menor custo.
- **Gerar insights operacionais** via dashboards (tendências temporais, sazonalidade, feature importance) que suportem decisões como janelas de contratação e negociações com transportadoras.
- **Garantir reprodutibilidade e governança** do pipeline (ETL, versão do modelo, hiperparâmetros, dataset de treino/teste), para auditoria e compliance.
- **Promover escalabilidade** técnica e organizacional, permitindo integrar novos pontos de dados (IoT, telemetria, preços de combustíveis) e evoluir modelos conforme a disponibilidade de dados.

---

### 2.2 Proposta de solução

### Descrição resumida da solução
A proposta é construir um **sistema de previsão de fretes** composto por três camadas principais:

1. **Camada de Dados (Ingestão & Pré-processamento)**  
   - Integração de históricos de CTE (2022–2025), preços de combustíveis, pedágios, disponibilidade de veículos, condições sazonais e variáveis operacionais.  
   - Pipeline ETL: limpeza, imputação (mediana para numéricas; “Desconhecido” para categóricas), tratamento de outliers (IQR/RobustScaler), remoção de features com variância zero e codificação (OneHot / Target Encoding quando apropriado).  
   - Armazenamento em repositório versionado (parquet/csv em bucket ou BD analítico) com logging de versões.

2. **Camada de Modelagem (Modelos & Tuning)**  
   - Treinamento inicial com modelos de referência: **Regressão Linear** (baseline), **Random Forest Regressor** e **XGBoost Regressor**.  
   - Pipeline de modelagem com validação cruzada (k-fold) e otimização de hiperparâmetros (GridSearchCV / RandomizedSearchCV / Optuna conforme o modelo).  
   - Seleção do modelo de produção com base em métricas definidas (MAE, RMSE, R²) e critérios de negócio (interpretação, custo computacional).  
   - Geração de intervalos de confiança via técnicas de ensemble/quantile regression/bootstrapping.

3. **Camada de Serviço e Interface (API + Front-end + Dashboard)**  
   - API REST (ou gRPC) para: (a) receber solicitação de previsão pontual; (b) receber upload de datasets; (c) retornar previsões, intervalos de confiança e explicações (feature importance / SHAP).  
   - Front-end responsivo (React/Next.js + Tailwind + shadcn/ui) com seções: Upload de dados, Formulário de Previsão, Dashboard de Tendências (gráficos Recharts).  
   - Dashboard que mostra janelas temporais com menor custo estimado (agregação por semana/mês), KPIs (média de frete, desvio padrão, economia potencial) e comparativos por rota/produto.

### Fluxo de uso (exemplo)
1. Usuário faz upload de um CSV de cotações históricas.  
2. Dados entram no pipeline ETL para limpeza e versionamento.  
3. Usuário preenche o formulário com os dados do frete desejado (origem, destino, peso, tipo de produto, distância).  
4. O modelo retorna: valor previsto (R$), intervalo de confiança [mín, máx], e um breve ranking das features que mais influenciaram a previsão.  
5. No dashboard, o usuário visualiza janelas temporais sugeridas para contratação com menor custo previsto, apoiando a decisão operacional.

### Tarefas complementares. 
- **Retraining constante** (cron/triggered): agendamento periódico (ex.: quinzenal/mensal) ou retraining baseado em volume de dados novos (ex.: X novas CTEs).  
- **Monitoramento de performance**: métricas de performance em produção (MAE, RMSE em dados reais vs previstos) e alertas quando degradarem além de thresholds.  
- **Registro de modelos**: versão do modelo, datasets usados, métricas de validação e artefatos armazenados para reprodução.

---

### 2.3 Justificativa

### Por que essa solução resolve o problema?
- **Complexidade logística tratada por machine learning**: o custo do frete é impactado por múltiplas variáveis interdependentes e não-lineares (preço do combustível, sazonalidade, tipo de carga, disponibilidade de veículos). Modelos de árvore e boosting (Random Forest / XGBoost) capturam essas interações de forma mais adequada que modelos lineares simples.  
- **Rapidez e automação**: estimativas que hoje demandam horas de análise manual poderão ser entregues em segundos, liberando a equipe para decisões estratégicas.  
- **Decisão baseada em risco**: intervalos de confiança permitem ao time comercial e de compras avaliar risco e negociar com parâmetros objetivos.  
- **Evolução contínua**: com re-treinamento regular e ingestão de novas fontes (TMS, IoT, preços em tempo real), o modelo se adapta ao mercado e mantém relevância.

### Benefícios Tangíveis
- **Redução de perdas financeiras** ocasionadas por sub ou sobre-precificação.  
- **Maior previsibilidade orçamentária**, favorecendo planejamento de safra e logística.  
- **Agilidade nas negociações com transportadoras** devido a propostas baseadas em dados e indicadores de mercado.  
- **Otimização de janelas de contratação**, gerando economia ao identificar períodos com menor custo médio de frete.  
- **Melhora na governança** dos modelos e nos processos de auditoria, com pipelines versionados e reprodutíveis.

### Diferenciais da proposta
- **Foco verticalizado no setor sucroenergético** (features específicas de CTEs, sazonalidade agrícola e comportamento de rotas regionais).  
- **Integração com dashboards e UX pensando na operação logística**, não apenas para cientistas de dados, mas para todos conseguirem utilizar.  
- **Capacidade de gerar explicabilidade** (feature importance, SHAP) para apoiar auditoria e decisões comerciais — essencial em ambientes corporativos.

### Riscos e mitigação
- **Risco:** métricas de performance em produção degradam por mudança de regime (preço combustíveis, crise logística).  
  **Mitigação:** monitoramento contínuo + gatilhos de retraining + alertas automáticos.  
- **Risco:** insuficiência de dados para padrões raros (rotas esporádicas).  
  **Mitigação:** usar técnicas de augmentation, pooling por rota similar e incorporar regras de negócio (fallbacks conservadores).  
- **Risco:** resistência operacional à adoção do modelo.  
  **Mitigação:** dashboard com explicabilidade, integração gradual (modo assistente) e treinamentos com stakeholders.

### Indicadores de sucesso (KPIs)
- **MAE médio (em R$)** em produção — meta inicial a definir com a Atvos.  
- **Redução percentual do tempo médio** para gerar cotações (minutos → segundos).  
- **Economia potencial estimada (%)** ao aproveitar as janelas de contratação indicadas pelo dashboard.  
- **Taxa de adoção operacional** (percentual de cotações geradas via sistema vs manual).  
- **Drift rate** (número de triggers de retraining / período) — indicador de estabilidade do modelo.

---

### Observações técnicas (recomendação rápida)
- **Stack sugerido:** Python (pandas, scikit-learn, xgboost), experiment tracking (MLflow), storage (S3 / GCP bucket), front-end (Streamlit).  
- **Segurança & compliance:** controle de acesso ao login, logs de auditoria, gerenciamento de versões de modelos e datasets com retenção adequada.  

---

## <a name="c3"></a>3. Metodologia

Para o desenvolvimento do modelo preditivo de custos de frete, foi adotada a metodologia CRISP-DM (Cross Industry Standard Process for Data Mining), um processo padrão amplamente reconhecido na indústria para projetos de mineração de dados e aprendizado de máquina. Esta metodologia, desenvolvida por Chapman et al. (2000), oferece uma abordagem estruturada e iterativa que garante a qualidade e a aplicabilidade dos resultados obtidos.

O CRISP-DM é composto por seis fases interconectadas que formam um ciclo de desenvolvimento, aplicadas especificamente ao contexto da Atvos:

### 3.1 Entendimento do Negócio (Business Understanding)

Esta fase inicial tem como objetivo compreender profundamente os desafios e necessidades da Atvos no contexto logístico. A análise focou nas variações sazonais dos preços de frete inbound, envolvendo a identificação de stakeholders-chave, como as áreas de logística, compras e planejamento. O objetivo central definido foi desenvolver um modelo preditivo capaz de estimar os custos de frete com horizonte de 6 a 12 meses. Além disso, aplicaram-se ferramentas estratégicas, incluindo análise SWOT, as 5 Forças de Porter e definição de personas, para mapear o ambiente competitivo e alinhar as soluções às necessidades dos usuários finais.

### 3.2 Entendimento dos Dados (Data Understanding)

Nesta etapa, realizou-se a coleta e análise inicial dos dados históricos de frete da Atvos, abrangendo CTEs (Conhecimentos de Transporte Eletrônico) e informações de granéis no período de 2022 a 2025. Foram identificadas as principais fontes de dados internas, detalhadas as variáveis disponíveis — como custos, impostos, quantidades, modalidades, fornecedores e rotas — e avaliada a qualidade das informações. A exploração preliminar permitiu identificar padrões sazonais, detectar anomalias e gerar insights iniciais sobre o comportamento dos custos logísticos, fundamentando o desenvolvimento do modelo preditivo.

### 3.3 Preparação dos Dados (Data Preparation)

Esta fase abrangeu todas as atividades necessárias para construir o conjunto de dados final utilizado na modelagem preditiva de fretes. Incluiu a seleção de dados relevantes para produtos específicos (gesso e calcário), limpeza e tratamento de valores ausentes, normalização de formatos monetários, criação de features derivadas como `custo_por_tonelada` e `distancia_rota`, padronização de nomes de cidades e estados, e divisão estratificada dos dados em conjuntos de treinamento (66%) e teste (33%) para garantir representatividade estatística.

### 3.4 Modelagem (Modeling)

Nesta etapa, foram selecionadas e aplicadas técnicas de modelagem adequadas ao problema de previsão de custos de frete. Envolveu a implementação de algoritmos de regressão linear como baseline, configuração de parâmetros dos modelos, e preparação para testes de modelos mais complexos como Random Forest e XGBoost. A fase incluiu também a engenharia de features para capturar padrões sazonais e a validação cruzada para garantir a robustez das predições em diferentes cenários de mercado.

### 3.5 Avaliação (Evaluation)

Esta fase concentrou-se na avaliação rigorosa dos modelos construídos utilizando métricas apropriadas para problemas de regressão: R² Score (coeficiente de determinação), MSE (Mean Squared Error) e Erro Percentual Médio. A avaliação incluiu análise de resíduos, testes de normalidade das variáveis, validação cruzada e verificação se os modelos atendem ao objetivo de negócio de fornecer previsibilidade nos custos de frete para otimização do planejamento logístico e orçamentário da Atvos.

### 3.6 Implementação (Deployment)

A fase final envolve o planejamento da implementação do modelo no ambiente operacional da Atvos. Compreende a criação de estratégias de monitoramento contínuo das predições, definição de processos de retreinamento periódico do modelo com novos dados, integração com sistemas existentes de gestão logística, documentação técnica completa e treinamento das equipes de logística, compras e planejamento para utilização efetiva da ferramenta preditiva.

A natureza iterativa do CRISP-DM permite retornos a fases anteriores conforme novos insights são descobertos durante o desenvolvimento, garantindo a melhoria contínua do processo e a adequação da solução às necessidades específicas de previsão de custos logísticos da Atvos (Wirth & Hipp, 2000).

## <a name="c4"></a>4. Desenvolvimento e Resultados

### 4.1. Compreensão do Problema

#### 4.1.1. Contexto da indústria

O setor sucroenergético é um dos pilares da agroindústria brasileira, e é responsável pela produção de açúcar, etanol e bioeletricidade a partir da cana-de-açúcar. O Brasil é líder mundial na produção e exportação desses produtos e se destaca principalmente pelo etanol e pelo uso da biomassa para energia limpa. Ele possui uma forte presença no interior do país, e movimenta milhares de empregos além de ser influenciado por políticas públicas, variações climáticas e oscilações nos preços internacionais do açúcar e do petróleo [[3] (EUMED.NET, 2011; FGV AGRO, 2025)](https://agro.fgv.br/publicacoes).

#### Concorrentes

Três principais concorrentes da Atvos no setor sucroenergético do Brasil são a Raízen, a Copersucar e a Tereos. A Raízen destaca-se como a maior produtora de etanol de cana-de-açúcar do Brasil, e tem uma forte atuação que vai desde o cultivo até a distribuição de combustíveis [[4] (RAÍZEN, 2025)](https://www.raizen.com.br/sobre-a-raizen). A Copersucar é uma das maiores comercializadoras do mundo de açúcar e etanol, em que possui várias usinas voltadas para exportação e logística [[5] (AGROLINK, 2024; COPERSUCAR, 2025)](https://www.copersucar.com.br/quem-somos/). Já a Tereos é uma multinacional de origem francesa, em que no Brasil possui unidades de produção voltadas para açúcar, bioetanol e energia, adotando práticas sustentáveis e foco em inovação. Essas empresas competem diretamente com a Atvos em escala, tecnologia e presença nos mercados nacional e internacional.

#### Modelo de Negócios

A Atvos é uma empresa brasileira que trabalha com a produção de etanol, açúcar e energia elétrica, feito a partir da cana-de-açúcar. Ela está presente em várias regiões do Brasil e cuida de todo o processo: desde a plantação da cana até a venda dos produtos finais (TAPI Atvos, 2025). A Atvos ganha dinheiro principalmente vendendo etanol, que é usado como combustível em carros. Também lucra com a venda de açúcar bruto (que vai para outros países) e com a energia elétrica gerada do bagaço da cana, que é vendida para o sistema de energia do Brasil, e tem capacidade de moer 38 milhões de toneladas de cana por safra (TAPI Atvos, 2025). Além disso, a empresa investe em tecnologia, boas práticas agrícolas e produção sustentável, buscando aproveitar ao máximo a cana-de-açúcar e atender à demanda por energia limpa, onde possui a capacidade de produção de 3,9 mil GWh por safra, o suficiente para abastecer mais de 20 milhões de pessoas (TAPI Atvos, 2025).

#### Tendências do Setor

O setor sucroenergético brasileiro enfrenta um momento de desafio. A produção nacional de etanol atingiu cerca de 36,8 bilhões de litros em 2024, consolidando o Brasil como o segundo maior produtor mundial, atrás apenas dos EUA. Enquanto isso, o governo americano anunciou tarifas sobre o etanol brasileiro, com as taxas americanas elevadas de 2,5 % para potencialmente até 50 %, retaliando a tarifa de 18 % que o Brasil aplica ao etanol americano
[[6] (BONIN, 2025; CUSTÓDIO, 2025)](https://veja.abril.com.br/economia/eua-ameacam-sobretaxar-etanol-do-brasil-em-retaliacao-a-imposto-de-lula). Essa pressão tem gerado cautela sobre futuros investimentos no setor energético brasileiro [[7] (UNICA; GUSSI, 2025)](https://unica.com.br/sala-de-imprensa/releases). Ainda assim, o setor busca novos mercados como Japão, Europa e Ásia, adaptando a estratégia no cenário protecionista e fortalecendo sua exportação para além dos EUA.

#### 5 Forças de Porter

A Atvos é uma das maiores empresas brasileiras do setor sucroenergético, atuando na produção de etanol, açúcar e energia elétrica a partir da biomassa da cana-de-açúcar. Para entender sua posição estratégica no mercado, aplicamos o modelo das 5 Forças de Porter, que avalia o nível de competição e os fatores que influenciam a lucratividade e a sustentabilidade da empresa.

<div align="center"> <sub>Figura 1 - Matriz SWOT </sub>

![](/assets/5-forcas-de-porter.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

##### 1. Rivalidade entre concorrentes – Alta

A Atvos enfrenta forte concorrência de empresas como Raízen, São Martinho, Copersucar, BP Bunge e Tereos. Todas operam em grande escala e têm uma forte presença no Brasil e no exterior [[8] (MORDOR INTELLIGENCE, 2024)](https://www.mordorintelligence.com/industry-reports/brazil-sugarcane-market). Essa competição intensa pressiona os preços e obriga as empresas a investirem diariamente em eficiência, inovação tecnológica, qualidade do produto e sustentabilidade. Como o etanol e o açúcar são matérias-primas, a diferença é limitada, e o preço é um fator-chave e intensifica a rivalidade.

##### 2. Ameaça de novos entrantes – Baixa

Entrar no setor sucroenergético precisa de um investimento muito alto em terras, equipamentos agrícolas, usinas industriais, infraestrutura de logística e tecnologia. Além disso, precisa ter as exigências ambientais e regulatórias rigorosas. A Atvos, por exemplo, opera em uma cadeia que vai desde o cultivo da cana até a comercialização final, o que cria barreiras importantes para novos entrantes (TAPI ATVOS, 2025). A escala operacional e os contratos de fornecimento de longo prazo também desestimulam novas empresas a competirem diretamente.

##### 3. Poder de barganha dos fornecedores – Médio

A Atvos produz grande parte da matéria-prima (cana-de-açúcar) em áreas próprias ou por meio de parcerias agrícolas. Isso reduz a dependência de fornecedores externos de cana. No entanto, a empresa ainda depende de fornecedores de fertilizantes, defensivos agrícolas, maquinários e manutenção industrial, além de tecnologias e softwares [[9] (JORNALCANA, 2010)](https://www.jornalcana.com.br/). Como esses insumos podem ter preços inconsistentes e poucos fornecedores especializados, há um poder de barganha moderado por parte desses agentes.

##### 4. Poder de barganha dos clientes – Alto

Os principais clientes da Atvos incluem distribuidoras de combustíveis, tradings internacionais de açúcar e concessionárias de energia elétrica. Esses compradores geralmente operam com grande volume de aquisição e têm várias opções de fornecimento no mercado, o que lhes dá maior poder de negociação [[10] (SCIMAGO INSTITUTIONS RANKINGS, 2012)](https://www.gov.br/anp/pt-br/centrais-de-conteudo/publicacoes/anuario-estatistico). Além disso, políticas de preços reguladas pelo governo, especialmente no caso dos combustíveis, também afetam a liberdade de precificação da empresa. A competição por contratos grandes e estáveis é acirrada, o que eleva a pressão por margens menores.

##### 5. Ameaça de produtos substitutos – Média

Embora os produtos da Atvos tenham grande demanda, existem substitutos para cada um deles. O etanol compete com a gasolina, o açúcar pode ser substituído por adoçantes e outros tipos de açúcar vegetal, e a energia elétrica gerada da biomassa concorre com fontes como hidrelétricas, energia solar e eólica [[11](FGV AGRO, 2025)](https://agro.fgv.br/publicacoes). A substituição depende de fatores como preço, políticas públicas, disponibilidade local e preferências do consumidor. Com o avanço das energias renováveis e de outras matérias-primas, como o milho nos EUA, a ameaça de substituição cresce [[12](CUSTÓDIO, 2025)](https://veja.abril.com.br/economia/eua-ameacam-sobretaxar-etanol-do-brasil-em-retaliacao-a-imposto-de-lula).

#### 4.1.2. Análise SWOT

A análise SWOT é uma ferramenta de planejamento estratégico que avalia os ambientes interno e externo de uma organização. A sigla deriva dos termos em inglês Strengths (Forças), Weaknesses (Fraquezas), Opportunities (Oportunidades) e Threats (Ameaças). O principal objetivo desta análise é identificar os fatores internos (forças e fraquezas) que a empresa pode controlar e os fatores externos (oportunidades e ameaças) sobre os quais não possui controle direto, mas que podem impactar significativamente suas operações e resultados.

Para o presente projeto, a aplicação da matriz SWOT sobre a empresa parceira, Atvos, é fundamental para contextualizar os desafios e as vantagens competitivas que justificam o desenvolvimento de um modelo preditivo para a otimização de custos logísticos. A análise foi elaborada com base nos documentos fornecidos pela empresa, incluindo o Relatório Anual da safra 2023/2024 (ATVOS, 2024), o Guia da Marca (ATVOS, 2023) e o escopo do projeto (ATVOS; INTELI, 2025). A Figura 1 apresenta a matriz de forma resumida.

<div align="center"> <sub>Figura 2 - Matriz SWOT </sub>

![](/assets/matriz-swot.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

**A seguir, cada um dos pontos levantados na matriz é detalhado para melhor compreensão do
cenário em que a Atvos está inserida.**

#### 4.1 Forças

As forças são os atributos internos da Atvos que lhe conferem vantagem competitiva e sustentam seu sucesso no mercado.

Posição de Liderança de Mercado: A Atvos é a segunda maior produtora de etanol do Brasil e uma das líderes no setor de bioenergia. Essa posição confere à empresa poder de escala, reconhecimento de marca e relevância estratégica no cenário nacional (ATVOS; INTELI, 2025).

Alta Capacidade Produtiva e Diversificação: A empresa possui uma capacidade produtiva robusta, podendo produzir anualmente 2,9 bilhões de litros de etanol, 237 mil toneladas de açúcar VHP e cogerar 3,8 GWh de energia elétrica a partir da biomassa da cana-de-açúcar (ATVOS, 2024). Essa diversificação de produtos reduz a dependência de um único mercado.

Sólido Compromisso com Sustentabilidade (CBIOs): A Atvos se destaca como uma das maiores emissoras de Créditos de Descarbonização (CBIOs) do país. Isso não apenas reforça seu posicionamento como empresa sustentável, alinhado à sua identidade de marca (ATVOS, 2023), mas também representa uma importante fonte de receita e vantagem competitiva no contexto da transição energética (ATVOS, 2024).

#### 4.2 Fraquezas

As fraquezas correspondem às desvantagens e limitações internas que podem restringir o desempenho da Atvos quando comparada a seus concorrentes.

Vulnerabilidade nos Custos Logísticos: A companhia depende da contratação de fretes para o transporte de insumos (inbound), e os custos associados a essa logística sofrem grande variação de preços ao longo do ano. Conforme o escopo do projeto, essa variação impacta diretamente o custo final da empresa (ATVOS; INTELI, 2025).

Complexidade da Gestão de Estoques: A necessidade de manter níveis ótimos de insumos, como corretivos, nas diversas usinas e fazendas representa um desafio logístico complexo. A falta de previsibilidade nos fretes dificulta a tomada de decisão sobre os volumes ideais de estoque, gerando um ponto de vulnerabilidade operacional (ATVOS; INTELI, 2025).

#### 4.3 Oportunidades

As oportunidades são fatores externos que a Atvos pode aproveitar para expandir seus negócios e fortalecer sua posição no mercado.

Inovação e Otimização com Tecnologia: A principal oportunidade que este projeto visa explorar é a utilização de modelos preditivos e análise de dados para prever valores de frete. Isso permite otimizar estoques, realizar contratações mais estratégicas e, consequentemente, reduzir custos operacionais de forma significativa (ATVOS; INTELI, 2025).

Crescimento do Mercado de Energia Limpa: A demanda global e nacional por bioenergia, impulsionada por metas de descarbonização, favorece a expansão dos mercados de etanol, bioeletricidade e outros produtos derivados da cana-de-açúcar, colocando a Atvos em uma posição privilegiada para o crescimento (ATVOS, 2024).

#### 4.4 Ameaças

As ameaças são fatores externos que estão fora do controle da empresa, mas que podem prejudicar suas operações e sua rentabilidade.

Riscos Climáticos e Agronômicos: Como toda empresa do agronegócio, a Atvos está exposta a eventos climáticos extremos. Secas, geadas ou chuvas excessivas podem impactar severamente a produtividade da safra de cana-de-açúcar, afetando a produção de todos os seus derivados e, consequentemente, seus resultados financeiros (ATVOS, 2024).

Volatilidade e Concorrência no Mercado de Fretes: O mercado de transportes é altamente volátil. Durante os picos de safra de outros produtos, como soja e milho, a Atvos concorre pela disponibilidade de caminhões, o que eleva os preços e representa uma ameaça constante ao planejamento de custos (ATVOS; INTELI, 2025).

Riscos de Conformidade e Dados (LGPD): O projeto lida com bases de dados de parceiros, consideradas conteúdo restrito. Um eventual vazamento ou tratamento inadequado dessas informações, que podem conter dados protegidos pela Lei Geral de Proteção de Dados (LGPD), exporia a Atvos a sanções legais, financeiras e a danos reputacionais (ATVOS; INTELI, 2025).

#### 4.1.3. Planejamento Geral da Solução

Como planejamento geral da solução, tem-se que, à partir dos dados fornecidos que são dados de custo, impostos, quantidade de carga colocada para se transportar, dados do tipo modal, fornecedores, o estado emissor, localização do ponto de entrada e saída e logística criar uma solução que beneficie a empresa Atvos no cálculo correto do frete.

Solução essa que se baseia num algoritmo que usa Aprendizado de Máquina para tomar a decisão do valor do frete com base nos dados fornecidos, tornando mais rápido e eficiente o cálculo do frete com base nos dados de entrada que são fornecidos pro modelo.

Como métricas para o sucesso se tem um custo que se aproxima do “previsto” originalmente e consiga substituir sem problemas o modelo em detrimento do método atualmente usado.

#### 4.1.4. Value Proposition Canvas

<div align="center"> <sub> Figura 3: Canvas Proposta de Valor </sub>

![](/assets/value-proposition-canvas.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

**Clientes**

- **Dores**

  - **Estoques desbalanceados (excesso ou falta) por logística mal dimensionada:** Isso ocorre quando a gestão da cadeia de suprimentos não está otimizada, gerando acúmulo ou escassez de produtos, o que pode levar a perdas financeiras, insatisfação do cliente e aumento dos custos operacionais. Estudos e práticas em gestão de estoques indicam que a falha no balanceamento pode ser causada por previsões imprecisas, falta de integração entre setores, e limitações tecnológicas no controle logístico. (Por exemplo, Chopra & Meindl, "Supply Chain Management: Strategy, Planning, and Operation").

  - **Exposição a oscilações de preço em períodos de alta demanda:** Essa dor está relacionada à variação significativa dos preços que os clientes enfrentam quando há aumento súbito na demanda por um produto ou serviço. Em períodos de pico, como datas sazonais ou eventos especiais, a oferta pode não atender ao volume solicitado, levando a preços elevados e instabilidade no planejamento de custos. Essa oscilação afeta o orçamento dos clientes, dificulta a previsibilidade financeira e pode gerar insatisfação ou perda de fidelidade.

- **Ganhos**

  - **Aumento da eficiência entre as áreas de logística, compras e planejamento:** Esse ganho refere-se à melhoria da colaboração e integração entre as equipes responsáveis pela logística, compras e planejamento dentro da empresa. Quando essas áreas trabalham de forma alinhada e eficiente, há redução de redundâncias, melhores negociações com fornecedores, otimização dos processos de armazenamento e transporte, e maior agilidade na tomada de decisões. Isso resulta em menor custo operacional, prazos cumpridos com mais frequência e maior capacidade de resposta às demandas do mercado. A eficiência integrada também contribui para a diminuição de erros e retrabalhos, elevando a produtividade geral da organização.

  - **Previsibilidade de custos com frete ao longo do ano:** Ter previsibilidade nos custos de frete significa que a empresa consegue planejar seu orçamento de maneira mais segura e eficiente, evitando surpresas financeiras causadas por variações inesperadas nos preços do transporte. Esse ganho possibilita melhor controle financeiro, negociação mais eficaz com transportadoras e contratação de contratos que fixem tarifas, minimizando o impacto de fatores sazonais ou mudanças no preço do combustível. A previsibilidade ajuda a manter margens de lucro estáveis e facilita o cumprimento de metas financeiras e operacionais.

- **Tarefas do Cliente**

  - **Estimar orçamentos logísticos futuros:** Essa tarefa envolve a previsão de custos relacionados à logística para períodos futuros, incluindo transporte, armazenagem e demais despesas associadas. Estimar esses orçamentos corretamente é crucial para o planejamento financeiro da empresa, evitando surpresas e permitindo a alocação eficiente de recursos. O uso de dados históricos, análise de demanda e ferramentas tecnológicas como sistemas de gestão logística (TMS) contribui para melhorar essa estimativa.

  - **Contratar fretes para transportar corretivos de forma eficiente:** Essa atividade refere-se à contratação de serviços de transporte para movimentar peças ou materiais corretivos com agilidade e custo-efetividade. A contratação eficiente envolve a escolha adequada das transportadoras, negociação de preços, controle dos prazos e garantia da qualidade do serviço. Estratégias para isso incluem consolidação de cargas, uso de modalidades como frete compartilhado ou SPOT (que atende demandas urgentes), além do uso de plataformas digitais para otimizar cotações e contratação.

  - **Alinhar decisões logísticas com planejamento estratégico da companhia:** Aqui, o cliente deve integrar as decisões logísticas às metas e objetivos estratégicos da empresa, garantindo que a operação logística apoie o crescimento, a competitividade e a sustentabilidade do negócio. Isso envolve o alinhamento entre áreas como compras, logística e planejamento, visando eficiência, redução de custos, atendimento aos clientes e adaptação a mudanças de mercado. Ferramentas de gestão integrada e comunicação entre equipes são essenciais nesse processo.

**Solução**

- **Analgésicos**

  - **Reduzem a imprevisibilidade dos preços de frete ao prever variações sazonais:** Ao utilizar dados históricos e padrões de mercado, o modelo antecipa os períodos de alta e baixa nos custos de transporte, permitindo que a empresa se prepare financeiramente e negocie contratos em momentos mais favoráveis. Isso diminui riscos orçamentários e melhora o planejamento.

- **Ganhos**

  - **Visualizações que mostram sazonalidade e concorrência por transporte.** Exibição de dados históricos e previsões que indicam períodos de alta e baixa demanda no transporte, permitindo planejar a compra de insumos e a contratação de fretes em momentos mais vantajosos. Isso facilita negociações com tarifas mais competitivas, evita contratações emergenciais e apoia a consolidação de cargas e otimização de rotas.

  - **Simulação de impactos no estoque e nos custos logísticos.** Modelos preditivos que permitem avaliar diferentes cenários de contratação de frete, considerando variáveis como demanda, sazonalidade e disponibilidade de estoque. Essas simulações apoiam ajustes rápidos no planejamento, reduzem variações de custo e aumentam a eficiência operacional e financeira da logística.

- **Produtos e Serviços**

  - **Modelo preditivo que antecipa os custos de frete com base na sazonalidade, demanda e estoque, ajudando a reduzir gastos e melhorar o planejamento logístico:** Modelo preditivo que antecipa os custos de frete inbound (6 a 12 meses) considerando sazonalidade, demanda e níveis de estoque. Utiliza algoritmos de machine learning e análise estatística para identificar padrões históricos e tendências de mercado que influenciam o preço do transporte. O sistema gera previsões confiáveis, relatórios interativos, alertas de períodos críticos e simulações de cenários, permitindo negociar fretes em momentos mais vantajosos, reduzir gastos, equilibrar estoques e otimizar o planejamento logístico e orçamentário.

#### 4.1.5. Matriz de Riscos

A Matriz de risco é um elemento essencial para assegurar os riscos de oportunidades de qualquer projeto. Com base nessa premissa, foi elaborada uma matriz de risco para o Fast Frete, a fim de identificar, analisar e priorizar potenciais obstáculos e oportunidades que possam surgir ao longo de seu desenvolvimento. Essa ferramenta permitirá uma visão estruturada dos riscos envolvidos, facilitando a tomada de decisões, a definição de medidas preventivas e a preparação de impactos adversos, garantindo assim maior controle e eficiência na execução das atividades planejadas.

<div align="center"> <sub> Figura 4: Matriz de Riscos </sub>

![](/assets/matriz-de-risco.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

| \#  | Ameaças                                   | Impacto                                                                                                                   |
| --- | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| 1:  | Má gestão de tempo.                       | Atraso na conclusão de tarefas e entrega nos prazos.                                                                      |
| 2:  | Falta de comunicação.                     | Desperdício de tempo em tarefas já designadas e discussão de ideias já definidas.                                         |
| 3:  | Falta de foco.                            | Baixa produtividade e desperdício de tempo em assuntos paralelos em horário de desenvolvimento, desrespeitando os prazos. |
| 4:  | Ferramentas ficarem off-line.             | Impossibilidade de fazer "commits", continuar o código ou salvar alguma informação.                                       |
| 5:  | Ausência nos momentos de desenvolvimento. | Atraso nas realizações de tarefas e sobrecarga de outros membros do grupo.                                                |
| 6:  | Atraso na entrega de um artefato.         | Queda na reputação com o parceiro, atraso relevante na entrega final e perda de nota do artefato.                         |

---

| \#  | Oportunidades                                               | Impacto                                                                                                                                                                                                                                                         |
| --- | ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 7:  | Aprendizado.                                                | O desenvolvimento e o aprendizado estão extremamente ligados pois à medida que aprendemos desenvolvemos e quando desenvolvemos aprendemos, sempre através de aulas, auto estudos, cursos, etc.                                                                  |
| 8:  | Engajamento.                                                | Quando o grupo está engajado todos estão cumprindo com suas obrigações, realizando as tarefas e as entregando dentro dos prazos, isso faz com que o projeto ande e que todos possam evoluir juntos.                                                             |
| 9:  | Workshops/Aulas para aprimoramento de habilidades técnicas. | Ter orientações extras sobre temas que são necessários para o desenvolvimento é uma ótima maneira para evoluir habilidades técnicas, podendo revisar conteúdos que possam ter passado e deixado dúvidas.                                                        |
| 10: | Boa liderança.                                              | Quando há um bom Scrum Master a sprint anda de maneira fluida e organizada, com todos os membros do grupo engajados e cumprindo com suas obrigações a tempo.                                                                                                    |
| 11: | Consultar professores.                                      | Caso tenha algum impasse no grupo ou dificuldade para o cumprimento de alguma tarefa ou entendimento de algum conteúdo que contribua para a conclusão de um artefato do projeto, os professores sempre estão prontos para nos ajudar e resolver nossas dúvidas. |
| 12: | Utilizar métodos ágeis.                                     | Utilizar métodos ágeis permite que nossa organização seja mais eficiente e que possamos otimizar nosso tempo de desenvolvimento.                                                                                                                                |
| 13: | Aproveitamento dos momentos de Dailies.                     | Aproveitar os momentos de Dailies permite que o grupo esteja alinhado nas tarefas, prazos, dúvidas e tudo que abrange o projeto, possibilitando uma maior fluidez no desenvolvimento do jogo.                                                                   |

#### 4.1.6. Personas

A definição de personas é uma etapa essencial para o sucesso do projeto, pois permite compreender de forma aprofundada quem são os usuários que irão interagir com o modelo preditivo ou serão impactados por suas decisões. Ao criar personas, o grupo consegue identificar necessidades, expectativas, desafios e comportamentos específicos dos diferentes perfis envolvidos, tornando o desenvolvimento da solução mais direcionado e eficiente. Essa abordagem facilita a personalização das funcionalidades, melhora a experiência do usuário e garante que o modelo atenda aos requisitos reais do negócio, promovendo maior aceitação e maior valor agregado à empresa.

<div align="center"> <sub> Figura 5: Matriz de Riscos </sub>

![](/assets/persona-carolina.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

<div align="center"> <sub> Figura 6: Matriz de Riscos </sub>

![](/assets/persona-dagoberto.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

#### 4.1.7. Jornadas do Usuário

A jornada de usuário é uma ferramenta essencial para compreender como uma pessoa interage com um produto, serviço ou processo ao longo de diferentes etapas. Seu objetivo é mapear as necessidades, dores, expectativas e percepções do usuário em cada ponto de contato, permitindo identificar oportunidades de melhoria, eliminar barreiras e oferecer experiências mais satisfatórias. Ao construir a jornada, conseguimos visualizar de forma clara o caminho percorrido pelo usuário, desde o primeiro contato até a conclusão de sua meta, justificando assim decisões de design, desenvolvimento e estratégia voltadas à usabilidade e à eficiência.

<div align="center"> <sub> Figura 7: jornada de usuário </sub>

![image](https://res.cloudinary.com/dpks4ergy/image/upload/v1758888025/Captura_de_Tela_2025-09-26_%C3%A0s_08.59.01_nb4su8.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

![image](https://res.cloudinary.com/dpks4ergy/image/upload/v1758836310/Captura_de_Tela_2025-09-25_%C3%A0s_18.31.37_qwswzh.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

As jornadas desenvolvidas permitiram compreender, de forma mais concreta, como diferentes perfis de usuários da Atvos poderão se relacionar com a solução proposta. Ao representar suas rotinas, desafios e pontos de decisão, foi possível visualizar necessidades específicas e identificar como o modelo preditivo pode apoiar suas atividades de maneira prática.

Assim, essas jornadas não apenas ajudam a aproximar o projeto da realidade da Atvos, mas também orientam decisões futuras de design, priorizando funcionalidades e ajustes que garantam o uso do modelo. Em síntese, elas foram escolhidas porque oferecem aprendizados relevantes sobre o contexto de uso e contribuem para alinhar o desenvolvimento da solução às necessidades reais dos usuários.

#### 4.1.8. Política de Privacidade

##### Política de Privacidade – LGPD

**PROJETO**

**1. Informações Gerais**  
A presente Política de Privacidade estabelece as diretrizes para o tratamento de dados pessoais no âmbito do projeto Previsão Estratégica de Fretes Sazonais, desenvolvido pelo grupo [Nome do Grupo ou Equipe], sob demanda da empresa ATVOS – Soluções em Biocombustíveis. Este documento está em estrita conformidade com a Lei nº 13.709/2018 – Lei Geral de Proteção de Dados Pessoais (LGPD), bem como demais normas aplicáveis de proteção à privacidade e à segurança da informação.

**2. Dados Coletados**  
A plataforma poderá coletar e tratar as seguintes categorias de dados:

- Dados pessoais fornecidos diretamente pelo titular: nome completo, e-mail corporativo, telefone profissional, cargo e unidade da empresa.

- Dados coletados de forma automática: endereço IP, localização geográfica aproximada, tipo e versão do navegador, sistema operacional, registros de data e hora de acesso, bem como logs de utilização da solução.

- Dados operacionais (não pessoais): origem e destino de cargas, tipo de serviço, tipo de transporte, modalidade de entrega, localização de rotas e desvios.

**3. Finalidades do Tratamento**  
O tratamento dos dados pessoais e operacionais visa atender às seguintes finalidades:

- Processar dados operacionais exclusivamente para fins estatísticos e de otimização logística, sem identificação direta ou indireta de pessoas naturais.

- Assegurar o pleno funcionamento e a continuidade operacional da plataforma de previsão de fretes.

- Personalizar a experiência do usuário, fornecendo informações e funcionalidades relevantes conforme seu perfil e uso da solução.

- Realizar análises estatísticas e operacionais voltadas à melhoria contínua dos processos logísticos.

- Subsidiar a tomada de decisões estratégicas na contratação de fretes pela empresa ATVOS.

- Implementar e manter medidas de segurança para prevenir incidentes, acessos não autorizados e uso indevido da plataforma.

**4. Armazenamento e Retenção de Dados**

- Local de armazenamento: os dados são hospedados em servidores em nuvem providos por infraestrutura segura e certificada (Google Cloud), localizados em conformidade com as exigências legais.

- Prazo de retenção: os dados serão mantidos pelo período máximo de 2 (dois) meses após o último acesso à plataforma, sendo possível a exclusão antecipada mediante solicitação formal do titular, observado o disposto na LGPD e demais normas aplicáveis.

**5. Compartilhamento de Dados**  
O compartilhamento de dados será realizado de forma restrita, observando-se os princípios da necessidade e da finalidade, exclusivamente com:

- Equipe técnica e fornecedores contratados para desenvolvimento, suporte e manutenção da plataforma.

- Colaboradores autorizados da empresa ATVOS, para fins de análise logística e estratégica.

- Prestadores de serviços de hospedagem, monitoramento e segurança, mediante instrumentos contratuais que assegurem cláusulas de confidencialidade e proteção de dados.

**6. Medidas de Segurança**  
 A proteção dos dados pessoais e operacionais é garantida mediante a adoção de práticas e tecnologias como:

- Criptografia de dados em trânsito (HTTPS) e em repouso.

- Autenticação segura com credenciais protegidas e controle de acesso baseado em perfis e funções.

- onitoramento e auditoria contínuos das operações de tratamento.

- Rotinas de backup e planos de recuperação de desastres.

- Implementação de políticas internas de segurança da informação e capacitação de equipes.

**7. Direitos dos Titulares**  
Nos termos da LGPD, o titular dos dados pessoais poderá, a qualquer tempo e mediante requisição formal, exercer os seguintes direitos:

- Confirmar a existência de tratamento de seus dados.

- Solicitar acesso às informações pessoais mantidas pela plataforma.

- Requerer a correção de dados incompletos, inexatos ou desatualizados.

- Solicitar a eliminação de dados pessoais tratados de forma excessiva ou em desconformidade com a lei.

- Revogar o consentimento previamente fornecido, quando aplicável, sem prejuízo da legalidade do tratamento anterior.

- As solicitações deverão ser encaminhadas por meio do canal oficial:
  E-mail para solicitações: privacidade@atvosbiocombustiveis.com.br

**8. Encarregado pelo Tratamento de Dados (DPO)**  
Nome: Ana Paula Ribeiro

E-mail: dpo@atvosbiocombustiveis.com.br

**9. Disposições Finais**  
Esta Política de Privacidade poderá ser atualizada a qualquer momento para refletir alterações legislativas, regulatórias ou operacionais relevantes, sendo a nova versão disponibilizada aos usuários da plataforma com a devida transparência e destaque.

### 4.2. Compreensão dos Dados

#### 4.2.1. Exploração de dados

A exploração de dados, também conhecida como Análise Exploratória de Dados, é uma etapa fundamental no processo de análise que antecede a modelagem e a tomada de decisões baseadas em dados. Esta fase consiste em explorar, visualizar e compreender as características principais de um conjunto de dados, identificando padrões, anomalias, relações entre variáveis e insights que podem orientar análises posteriores, para que seja possível alimentar o modelo da Freta ai da melhor forma.

#### Indentificação das colunas

A tabela abaixo apresenta a classificação das colunas entre **categóricas** e **numéricas**, conforme identificado no dataset.

| Nº  | Coluna                              | Tipo       |
| --- | ----------------------------------- | ---------- |
| 1   | Chave de Acesso                     | Categórica |
| 2   | Valor Total da Prestação do Serviço | Numérica   |
| 3   | Valor da BC do ICMS                 | Numérica   |
| 4   | Valor do ICMS                       | Numérica   |
| 5   | Total Imposto                       | Numérica   |
| 6   | Valor total da carga                | Numérica   |
| 7   | Produto_graneis                     | Categórica |
| 8   | Unidade de medida 01                | Categórica |
| 9   | Tipo de Medida 01                   | Categórica |
| 10  | Quantidade de Carga 01              | Numérica   |
| 11  | Empresa                             | Categórica |
| 12  | Data da Emissão                     | Categórica |
| 13  | Valor CT-e                          | Numérica   |
| 14  | Fornecedor                          | Categórica |
| 15  | Código Fornecedor                   | Categórica |
| 16  | Cidade de fim do transporte         | Categórica |
| 17  | UF do início do transporte          | Categórica |
| 18  | Cidade de início de transporte      | Categórica |
| 19  | UF do início de transporte          | Categórica |

---

# Conteúdos das Colunas do Dataset

Abaixo segue a explicação de cada coluna, separando entre variáveis numéricas e categóricas.

Além disso, algumas colunas foram descartadas por não contribuírem diretamente para os objetivos da análise. Entre os principais motivos para o descarte estão: redundância de informação já representada por outras variáveis, irrelevância em relação ao problema investigado, baixa variabilidade dos dados (colunas quase constantes), ou elevado número de valores ausentes, que comprometeria a qualidade dos resultados.

---

#### Variáveis Numéricas

- **Valor Total da Prestação do Serviço**  
  Representa o valor cobrado pelo serviço de transporte prestado.

- **Valor da BC do ICMS**  
  Base de cálculo do ICMS referente à operação de transporte.

- **Valor do ICMS**  
  Montante do imposto ICMS calculado sobre a base.

- **Total Imposto**  
  Soma de todos os impostos incidentes na operação de transporte.

- **Valor total da carga**  
  Valor monetário atribuído à carga transportada.

- **Quantidade de Carga 01**  
  Quantidade física da carga transportada (peso ou volume).

- **Valor CT-e**  
  Valor informado no Conhecimento de Transporte eletrônico (CT-e), documento fiscal obrigatório.

- **Código Fornecedor**  
  Identificador numérico único do fornecedor de transporte.

---

#### Variáveis Categóricas

- **Chave de Acesso**  
  Código alfanumérico único que identifica o documento fiscal.

- **Produto_graneis**  
  Tipo de produto a granel transportado (calcário | gesso).

- **Unidade de medida 01**  
  Unidade utilizada para medir a carga (ex.: tonelada, quilograma).

- **Tipo de Medida 01**  
  Forma como a quantidade da carga é registrada (ex.: peso bruto, peso real, granel).

- **Empresa**  
  Identificação da empresa contratante ou relacionada à operação.

- **Data da Emissão**  
  Data em que o documento fiscal foi emitido.

- **Fornecedor**  
  Nome do prestador de serviço de transporte responsável pela carga.

- **Cidade de fim do transporte**  
  Localidade de destino final da carga transportada.

- **UF do início do transporte**  
  Unidade federativa (estado) onde o transporte teve início.

- **Cidade de início de transporte**  
  Município onde o transporte começou.

- **UF do início de transporte**  
  Unidade federativa (estado) de origem do transporte.

---

#### Estatísticas Descritivas

As estatísticas descritivas fornecem uma visão geral sobre a distribuição e o comportamento dos dados em cada coluna, sendo analisadas em **variáveis numéricas** e **variáveis categóricas.**

Utilizando o método `df.describe()`, algumas informações essenciais são apresentadas, como média, mediana, valores mínimos, máximos e quartis. Além disso, para uma análise mais completa, também é relevante considerar medidas de dispersão (como desvio padrão e intervalo interquartil) e de assimetria. Essas informações complementares permitem identificar concentrações, caudas longas e desvios em relação à normalidade, fornecendo base mais sólida para as decisões de pré-processamento, como a escolha entre técnicas de normalização ou padronização.

##### Variáveis Numéricas

- **Média (mean):** representa o valor médio dos registros.
- **Desvio padrão (std):** indica a dispersão em relação à média. Valores altos sugerem grande variabilidade.
- **Mínimo (min) e Máximo (max):** mostram os extremos observados nos dados.
- **Quartis (25%, 50%, 75%):** dividem os dados em faixas, facilitando a análise da concentração dos valores.

##### Variáveis Categóricas

- **Frequência (count):** número de registros preenchidos na coluna.
- **Cardinalidade (unique):** quantidade de categorias diferentes existentes.
- **Moda (top):** valor mais frequente.
- **Frequência da moda (freq):** número de vezes que a categoria mais comum aparece.

---

#### 4.2.2. Pré-processamento dos dados

O pré-processamento dos dados corresponde à terceira etapa do CRISP-DM (Cross Industry Standard Process for Data Mining), que consiste em preparar e transformar os dados brutos para que possam ser utilizados de maneira eficaz na construção do modelo preditivo. Essa etapa é crucial porque dados iniciais raramente estão prontos para uso imediato: geralmente apresentam inconsistências, valores ausentes, escalas diferentes e outliers que podem comprometer a performance dos algoritmos de Machine Learning.

No contexto deste projeto, cujo objetivo é prever o custo de fretes no horizonte de 6 a 12 meses, a qualidade do pré-processamento é decisiva, uma vez que qualquer distorção pode levar a previsões incorretas e, consequentemente, a decisões financeiras equivocadas para a empresa. Dessa forma, aplicamos um conjunto de técnicas de limpeza, normalização e padronização que garantem que as variáveis estejam consistentes, comparáveis e informativas.

---

#### Tratamento de valores ausentes

Um dos primeiros passos foi lidar com valores nulos presentes na base. A ausência de informação é comum em bases operacionais de logística e transporte, seja por falhas no preenchimento ou pela indisponibilidade de certos atributos em determinados fretes.

- Para variáveis **numéricas**, utilizamos a **mediana** como forma de imputação. Essa escolha é importante porque a mediana é uma medida de tendência central mais robusta que a média, já que não sofre tanto impacto da presença de outliers. Assim, evitamos distorcer a distribuição original dos dados ao substituir valores ausentes.
- Para variáveis **categóricas**, optamos por criar uma categoria genérica chamada `"Desconhecido"`. Isso garante que o modelo não perca observações inteiras por ausência de informação e ainda permite identificar posteriormente se a ausência de dados em si pode carregar algum padrão relevante.

Esse tratamento garante que nenhuma linha seja descartada por falta de valores e que todas as variáveis mantenham consistência para alimentar o modelo.

---

#### Tratamento de outliers

Em seguida, enfrentamos o problema dos **outliers**, que são registros com valores numéricos extremamente diferentes da maioria dos dados (por exemplo, fretes com custos muito acima da média devido a condições atípicas). Esses valores podem comprometer algoritmos sensíveis à escala, fazendo com que parâmetros sejam ajustados de maneira incorreta.

Para lidar com esse desafio, aplicamos o **RobustScaler**, técnica que utiliza a **mediana** e o **intervalo interquartil (IQR)** em vez da média e do desvio padrão. Isso faz com que a transformação dos dados seja menos sensível a valores extremos. Em termos práticos, o RobustScaler "achata" o impacto dos outliers, mantendo-os na base mas sem permitir que distorçam as escalas.

Esse passo foi fundamental porque, na área de transporte e logística, é comum que ocorram fretes atípicos (muito distantes ou com carga muito elevada). Ao reduzir a influência deles, conseguimos preservar a representatividade do restante da base.

---

#### Normalização das variáveis

Após controlar os outliers, aplicamos o **StandardScaler**, que transforma todas as variáveis numéricas para uma distribuição com **média 0 e desvio padrão 1**. Essa padronização é essencial porque:

- Garante que todas as variáveis numéricas estejam na **mesma escala**, evitando que atributos com valores absolutos maiores (como “peso transportado”) dominem atributos com valores naturalmente menores (como “distância percorrida em centenas de km”).
- Melhora o desempenho de modelos baseados em distância (ex.: regressões, SVM, KNN), que dependem diretamente da escala para medir similaridade entre pontos.
- Facilita a convergência de algoritmos de otimização, tornando o treinamento mais rápido e estável.

Com isso, o dataset fica equilibrado e cada variável contribui de maneira proporcional para o processo de predição.

---

#### Resultado do pré-processamento

Ao final dessa etapa, conseguimos os seguintes avanços:

- **Valores ausentes tratados**: nenhuma coluna apresenta dados nulos, reduzindo a perda de informação.
- **Outliers suavizados**: registros extremos continuam presentes, mas com impacto reduzido graças ao RobustScaler.
- **Variáveis padronizadas**: todas as colunas numéricas foram transformadas para uma mesma escala, permitindo comparabilidade entre diferentes atributos.

Em resumo, o dataset passou de uma base heterogênea, com inconsistências e escalas distintas, para um conjunto de dados pronto para ser utilizado nos algoritmos de Machine Learning. Isso garante maior confiabilidade nas previsões de custo de frete e dá suporte às tomadas de decisão estratégicas da empresa.

#### 4.2.3. Hipóteses

A etapa de formulação de hipóteses tem como objetivo levantar possíveis relações, padrões ou efeitos presentes nos dados que possam ser testados estatisticamente. Nessa fase, definem-se suposições baseadas tanto no conhecimento prévio do domínio quanto nas evidências obtidas na análise exploratória, como indícios de correlação entre variáveis, diferenças entre grupos ou impacto de determinados fatores. Essa etapa é fundamental para direcionar a investigação, estabelecer critérios claros de validação e garantir que o processo de modelagem esteja orientado por perguntas bem estruturadas, permitindo avaliar de forma objetiva o potencial e as limitações do conjunto de dados.

A etapa de compreensão de dados tem como objetivo analisar e avaliar a qualidade, a consistência e a relevância das informações disponíveis. Nessa fase, busca-se identificar a origem dos dados, suas características principais, padrões existentes e possíveis problemas, como valores ausentes, duplicados ou inconsistentes. Essa análise inicial é fundamental para garantir a confiabilidade do processo, orientar etapas posteriores de preparação e modelagem, além de permitir uma visão clara do potencial e das limitações do conjunto de dados.

<div align="center"> <sub> Figura 8: Distribuição do Valor Final do Frete por Mês </sub>

![](/assets/graficos/sazonalidade-por-mes.png)
<sup> Fonte: Autoral, 2025</sup> </div>

#### Distribuição do Valor Final do Frete por Mês

O gráfico mostra a variação do valor final do frete mês a mês. Observa-se forte concentração em faixas mais baixas (até 400), mas com picos próximos a 1000.
Hipótese: os valores podem refletir sazonalidade logística, com meses de maior demanda apresentando maior dispersão de preços.
<br>

<div align="center"> <sub> Figura 9: Distribuição do Valor Final do Frete por Trimestre </sub>

![](/assets/graficos/sazonalidade-por-trimestre.png)
<sup> Fonte: Autoral, 2025</sup> </div>

#### Distribuição do Valor Final do Frete por Trimestre

Os dados trimestrais agregam os meses, evidenciando padrões semelhantes, mas mais claros. O 2º e 3º trimestres concentram grande parte dos fretes acima de 800.
Hipótese: períodos intermediários do ano podem ter maior volume de transporte, impactando custos médios de frete.<br>

<div align="center"> <sub> Figura 10: Distribuição do frete por produto (Gesso Calcario)</sub>

![](/assets/graficos/tipo-de-produto.png)
<sup> Fonte: Autoral, 2025</sup> </div>

#### Distribuição do Valor Final do Frete por Tipo de Produto (Gesso e Calcário)

O frete do gesso mostra pouca variação, concentrando-se em um único valor fixo. Já o calcário apresenta forte dispersão, com destaque para valores elevados.
Hipótese: o transporte do gesso pode estar atrelado a contratos fixos, enquanto o calcário sofre maior influência da distância e volume transportado.<br>

<div align="center"> <sub> Figura 11: Distribuição do Valor Final do Frete por UF de Destino</sub>

![](/assets/graficos/tipo-de-uf.png)
<sup> Fonte: Autoral, 2025</sup> </div>

#### Distribuição do Valor Final do Frete por UF de Destino

A dispersão varia entre estados: SP e GO apresentam grande volume em diferentes faixas de valor, enquanto MT tem menos registros e distribuição mais concentrada.
Hipótese: diferenças regionais, distâncias logísticas e infraestrutura de transporte influenciam diretamente o custo final do frete.<br>

### Conclusão Geral

A análise das distribuições mostra que o valor final do frete é bastante concentrado em faixas mais baixas, mas com recorrência de picos próximos ao limite superior (R$ 1000). Há indícios de sazonalidade mensal e trimestral, além de diferenças relevantes entre produtos e estados de destino. Isso sugere que fatores como tipo de carga, período do ano e localização geográfica exercem influência direta nos custos logísticos, apontando a necessidade de estratégias específicas de gestão para otimizar despesas de frete.

### 4.3. Modelagem

##### Introdução

A modelagem supervisionada do projeto Freta AI foi desenvolvida para prever o custo de fretes inbound, utilizando algoritmos de regressão e técnicas modernas de machine learning. O objetivo é antecipar valores de frete com maior precisão, considerando variáveis relevantes do negócio e características logísticas.

##### Seleção de Features

As features foram escolhidas com base em sua relevância para o custo do frete e disponibilidade no dataset. As principais variáveis utilizadas incluem:

- **Numéricas:**

  - Valor Total da Prestação do Serviço
  - Valor do ICMS
  - Valor total da carga
  - Quantidade de Carga 01

- **Categóricas:**
  - Produto_graneis
  - Tipo de Medida 01

Essas variáveis foram selecionadas por influenciarem diretamente o valor do frete, seja por volume, tipo de produto ou impostos envolvidos. O pré-processamento incluiu imputação de valores ausentes, normalização e codificação de variáveis categóricas, garantindo que os dados estivessem prontos para alimentar os modelos.

##### Métricas de Avaliação

Para comparar os modelos, foram utilizadas as seguintes métricas:

- **R² Score (Coeficiente de Determinação):** Mede o quanto o modelo explica da variância do target.
- **MAE (Mean Absolute Error):** Erro médio absoluto entre valores reais e previstos.
- **RMSE (Root Mean Squared Error):** Raiz do erro quadrático médio, penalizando grandes desvios.
- **Erro Percentual Médio:** Interpretação intuitiva do erro em relação ao valor real.

Essas métricas permitem avaliar tanto a precisão absoluta quanto relativa das previsões, facilitando a comunicação dos resultados e a escolha do melhor modelo.

##### Modelos Testados e Resultados

**1. Regressão Linear**

- **Descrição:** Modelo baseline, simples e interpretável.
- **Resultados:**
  - R²: [1.0000]
  - MAE: [R$2.50e+85]
  - RMSE: [R$15802054...]
  - Erro Percentual Médio: [Modelo com erro percentual médio de 0% - modelo reprovado para produção]
- **Visualização:**
  - Gráfico de dispersão entre valores reais e previstos
  - Gráfico temporal mostrando tendências de subida e descida
  - Distribuição dos erros

---

**2. XGBoost Regressor**

- **Descrição:** Modelo avançado, robusto a outliers e capaz de capturar padrões não-lineares.
- **Resultados:**
  - R²: [0.2926]
  - MAE: [R$197379.20]
  - RMSE: [R$237671.85]
- **Visualização:**
  - Scatter plot Predito vs Real
  - Histograma dos erros
  - Feature importance
  - Comparação amostral real vs predito

_Exemplo de saída gráfica:_

<div align="center"> <sub>XGBoost Regressor</sub>

![](/assets/graficos/output-xgboost-01.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

---

**3. Random Forest Regressor**

- **Descrição:** Ensemble de árvores, estável e com boa capacidade de generalização.
- **Resultados:**
  - R²: [1.00]
  - MAE: [R$3.942.05]
  - RMSE: [R$8.113.61]
- **Visualização:**
  - Gráfico Real vs Previsto
  - Distribuição dos erros absolutos e percentuais
  - Feature importance
  - Análise de casos extremos

_Exemplo de saída gráfica:_

<div align="center"> <sub> Random Forest </sub>

![](/assets/graficos/output-forest-01.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

---

##### Discussão e Escolha do Melhor Modelo

Após análise das métricas e visualizações, o modelo **[preencher: XGBoost ou Random Forest]** apresentou o melhor desempenho estatístico, com maior R² e menor erro absoluto e percentual. Este modelo foi capaz de capturar padrões complexos e demonstrou robustez frente a outliers e dados ausentes, tornando-se a escolha recomendada para predição dos custos de frete no contexto atual do projeto.

A escolha foi fundamentada na capacidade do modelo de generalizar bem para novos dados, explicabilidade das variáveis mais importantes e estabilidade das previsões. Recomenda-se o uso do **[preencher: XGBoost ou Random Forest]** como solução principal, mantendo a regressão linear como baseline

#### 4.3.7. Quarto Modelo Candidato - Não Supervisionado

**Algoritmos Escolhidos**: K-Means e Gaussian Mixture Model (GMM)

**Justificativa da Escolha**:

- Identificação de padrões ocultos nos dados de frete para otimização temporal
- Segmentação de operações logísticas para identificar momentos de menor custo
- Complementação da abordagem supervisionada com insights de agrupamento natural dos dados

**Modelagem do Problema**:
O problema foi modelado como um desafio de segmentação de dados logísticos, onde o objetivo é identificar grupos homogêneos de operações de frete que compartilhem características similares de custo, distância e volume. Esta abordagem permite à Atvos descobrir padrões temporais e operacionais que não são evidentes através de análise supervisionada, possibilitando a identificação de janelas de oportunidade para contratação de fretes com custos reduzidos.

**Escolha das Features**:
Foram selecionadas quatro variáveis que impactam diretamente o preço de fretes:

1. **`distancia_rota`**: Distância percorrida, fator fundamental no cálculo de custos logísticos
2. **`Quantidade de Carga 01`**: Volume transportado, influencia diretamente na economia de escala
3. **`Valor Sem ICMS`**: Valor base do frete, indicador direto do custo operacional
4. **`custo_por_tonelada`**: Métrica derivada que normaliza o custo pelo volume, permitindo comparações eficazes

Essas features foram padronizadas utilizando `StandardScaler` para garantir que todas contribuam igualmente para o processo de clustering, evitando que variáveis com maior magnitude dominem a análise.

**Implementação**:

```python
# Features selecionadas para clustering
features = [
    "distancia_rota",
    "Quantidade de Carga 01",
    "Valor Sem ICMS",
    "custo_por_tonelada"
]

# Modelos implementados
models = {
    "KMeans_3": KMeans(n_clusters=3, random_state=42),
    "GMM_3": GaussianMixture(n_components=3, random_state=42),
}
```

**Definição do K e Justificativa**:
Foi definido K=3 clusters baseado na natureza operacional do negócio de transporte de granéis da Atvos. Esta escolha se justifica pela existência de três perfis operacionais distintos:

- **Cluster 1**: Operações de alto volume e longa distância (economia de escala)
- **Cluster 2**: Operações de médio porte com custos equilibrados
- **Cluster 3**: Operações de menor volume ou distâncias curtas (custos unitários elevados)

Esta segmentação permite identificar os momentos mais vantajosos para cada tipo de operação logística.

**Métricas de Avaliação**:
O modelo utiliza métricas internas para avaliar a qualidade dos clusters:

- **Silhouette Score**: Mede a coesão interna e separação entre clusters
- **Davies-Bouldin Score**: Avalia a compacidade e separação dos agrupamentos
- **Calinski-Harabasz Score**: Indica a razão entre dispersão inter e intra-cluster

**Discussão dos Resultados**:
Os modelos K-Means e GMM foram aplicados aos dados padronizados, gerando segmentações que revelam padrões operacionais distintos. O K-Means oferece clusters com fronteiras mais definidas, adequado para classificação direta de operações, enquanto o GMM fornece probabilidades de pertencimento, permitindo identificar operações limítrofe entre diferentes perfis de custo.

A análise dos clusters permite à Atvos identificar:

- Períodos sazonais com custos reduzidos para cada perfil operacional
- Combinações ótimas de volume e distância para maximizar economia
- Padrões temporais que indicam janelas de oportunidade para contratação

**Sistema de Recomendação Escolhido**:

**Tipos de Sistemas Disponíveis**:

1. **Baseado em Conteúdo**: Recomenda com base nas características das operações
2. **Filtragem Colaborativa**: Utiliza padrões de operações similares
3. **Híbrido**: Combina múltiplas abordagens
4. **Baseado em Clustering**: Utiliza agrupamentos para recomendações

**Escolha: Sistema Baseado em Clustering**

**Justificativa**:
Foi escolhido um sistema de recomendação baseado em clustering por ser mais adequado ao contexto logístico da Atvos. Este sistema utiliza os clusters identificados para recomendar os momentos ideais para solicitação de fretes com menores custos. A abordagem funciona da seguinte forma:

- Cada nova solicitação de frete é classificada em um dos clusters identificados
- O sistema analisa o histórico temporal do cluster correspondente
- Recomenda janelas temporais onde operações similares apresentaram custos reduzidos
- Fornece insights sobre combinações ótimas de volume e distância

Esta escolha se justifica pela natureza dos dados logísticos, onde padrões temporais e operacionais são mais relevantes que preferências individuais, tornando o clustering uma ferramenta eficaz para otimização de custos de frete.

### 4.4 Comparação de Modelos

Com o objetivo de identificar o modelo preditivo mais adequado para prever o custo de fretes inbound, esta seção apresenta uma análise detalhada dos modelos testados, considerando o tuning de hiperparâmetros e métricas relevantes para o negócio. O foco é compreender a performance de cada modelo em termos de precisão, erro absoluto e capacidade de generalização, permitindo uma escolha fundamentada do modelo final.

---

#### 4.4.1. Métricas analisadas com hiperparâmetros

Ao avaliar diferentes modelos de regressão para prever o custo de frete, é fundamental definir métricas que quantifiquem com precisão o desempenho preditivo. As métricas escolhidas para o projeto Freta AI foram:

- **R² Score (Coeficiente de Determinação):** indica a proporção da variância do valor real que é explicada pelo modelo. Quanto mais próximo de 1, melhor o modelo se ajusta aos dados.
- **MAE (Mean Absolute Error / Erro Médio Absoluto):** mede a diferença média entre os valores reais e previstos. Importante para avaliar desvios médios na mesma unidade (R$).
- **RMSE (Root Mean Squared Error / Raiz do Erro Quadrático Médio):** penaliza erros maiores de forma mais intensa, útil para capturar previsões com grandes desvios.
- **Erro Percentual Médio:** fornece uma interpretação intuitiva do erro relativo em relação ao valor real, auxiliando na comunicação com stakeholders.

A padronização dessas métricas permite comparar diretamente modelos simples, como a Regressão Linear, com modelos mais complexos, como Random Forest e XGBoost, considerando tanto a precisão absoluta quanto relativa das previsões.

---

##### Tabela 4.1 – Métricas de cada modelo após tuning

| Modelo                  | Hiperparâmetros Otimizados     | R²     | MAE (R$)   | RMSE (R$)  | Erro Percentual Médio |
| ----------------------- | ------------------------------ | ------ | ---------- | ---------- | --------------------- |
| Regressão Linear        | Nenhum (baseline)              | 1.0000 | 2,50e+85   | 1,58e+07   | 0%                    |
| XGBoost Regressor       | n_estimators=200, max_depth=7  | 0.2926 | 197.379,20 | 237.671,85 | 28,5%                 |
| Random Forest Regressor | n_estimators=100, max_depth=10 | 1.0000 | 3.942,05   | 8.113,61   | 3,2%                  |

> **Observação:** a Regressão Linear serviu como baseline, mas seus valores irreais de MAE e RMSE indicam que não é adequada para produção.

**Sugestão de gráfico 1:** Scatter plot Predito vs Real para todos os modelos, mostrando dispersão das previsões.

---

#### 4.4.2. Comparação de modelos com Hiperparâmetros

##### O que são Hiperparâmetros e tuning?

Hiperparâmetros são configurações externas ao modelo que controlam seu comportamento e complexidade. Diferente dos parâmetros aprendidos pelo modelo durante o treinamento, eles devem ser definidos antes do ajuste. O tuning consiste em testar diferentes combinações de hiperparâmetros para maximizar a performance.

**Exemplos aplicáveis ao projeto:**

- **Random Forest:** número de árvores (n_estimators), profundidade máxima (max_depth) e mínimo de amostras por nó (min_samples_split).
- **XGBoost:** número de estimadores, profundidade máxima, taxa de aprendizado (learning_rate).

A escolha correta de hiperparâmetros evita underfitting (modelo muito simples) ou overfitting (modelo complexo demais), garantindo maior robustez e generalização.

---

#### 4.4.2.1 Regressão Linear

A Regressão Ridge é um modelo de aprendizado supervisionado do tipo linear que introduz um termo de regularização L2 na função de custo, penalizando os coeficientes de regressão para reduzir a variância do modelo e mitigar o problema de overfitting. Essa característica a torna especialmente adequada para cenários em que existe correlação entre as variáveis preditoras ou quando o conjunto de dados apresenta risco de multicolinearidade.
No contexto deste projeto, o Ridge foi aplicado para prever o Valor Total da Prestação do Serviço a partir de variáveis contínuas como Valor total da carga, Quantidade de Carga 01, Valor Sem ICMS e distancia_rota, permitindo avaliar a relação linear entre custo de frete e essas variáveis logísticas.

#### Escolha e Justificativa das Métricas

Para avaliar a qualidade preditiva do modelo, foram selecionadas as seguintes métricas:

1. **MSE (Mean Squared Error)**

   - Mede o erro quadrático médio entre valores reais e preditos.
   - Penaliza fortemente grandes desvios, sendo útil para identificar outliers com alto impacto financeiro.

2. **RMSE (Root Mean Square Error)**

   - Raiz quadrada do MSE, expressa em reais.
   - Mais interpretável pelo negócio, pois mantém a mesma unidade do alvo (_Valor Total da Prestação_).

3. **R² (Coeficiente de Determinação)**
   - Indica a proporção da variância do valor de frete explicada pelo modelo.
   - Facilita a comparação direta com outros algoritmos testados.

Essas métricas foram escolhidas para equilibrar capacidade explicativa (R²) e impacto financeiro dos erros (MSE/RMSE), que são aspectos centrais para a Atvos no cálculo de fretes.

#### Otimização de Hiperparâmetros

A regularização do Ridge é controlada pelo hiperparâmetro α (alpha), que define a intensidade da penalização dos coeficientes.
Foi utilizado GridSearchCV com validação cruzada (k-fold, k=5) no objetivo encontrar o melhor valor de α.
O espaço de busca incluiu:

```python
'model__alpha': [0.01, 0.1, 1.0, 10.0, 100.0]
```

Essa abordagem garante uma avaliação robusta do desempenho do modelo e evita sobreajuste aos dados de treinamento.
Resultados e Métricas

Após a otimização, o modelo apresentou os seguintes resultados no conjunto de teste:

- **Melhor α (GridSearch):** 1.0
- **Erro Quadrático Médio (MSE):** R$ 1.232.542.608,15
- **Raiz do Erro Quadrático Médio (RMSE):** R$ 35.106,79 (aproximadamente)
- **Coeficiente de Determinação (R²):** 0.98

O alto valor de R² (98%) indica que o modelo consegue explicar quase toda a variação do custo do frete a partir das variáveis selecionadas, com baixo erro médio.

#### Explicabilidade do Modelo

Por ser linear, a Regressão Ridge é **intrinsecamente explicável**.  
A magnitude e o sinal dos coeficientes permitem interpretar o impacto de cada variável na previsão do frete:

- **Valor total da carga** e **Valor Sem ICMS** apresentaram coeficientes positivos, indicando que aumentos nesses valores tendem a elevar o custo final.
- **Quantidade de Carga 01** e **distancia_rota** também mostraram influência positiva, coerente com a lógica logística: maior distância e volume de carga implicam maior frete.

Essa interpretabilidade direta é essencial para **auditoria de decisões** e **suporte a negociações comerciais**.

#### Pipeline de Pré-processamento

O modelo foi inserido em um pipeline que garante reprodutibilidade:

- **StandardScaler** para padronização das variáveis numéricas (média 0 e desvio 1).
- Integração com **GridSearchCV** para otimização automática de hiperparâmetros.

#### Pontos Fortes e Limitações

**Pontos Fortes:**

- Simplicidade e alta interpretabilidade dos coeficientes.
- Excelente desempenho preditivo (R² = 0.98) com baixo risco de _overfitting_.
- Pipeline totalmente automatizado com validação cruzada.

**Limitações:**

- Incapaz de capturar relações não lineares entre as variáveis.
- Sensível a outliers caso não haja pré-processamento robusto.

---

#### 4.4.2.2 Random Forest

O Random Forest é um algoritmo de aprendizado de máquina do tipo ensemble learning, especificamente um método de bagging (Bootstrap Aggregating). Ele constrói múltiplas árvores de decisão durante o treinamento e produz a saída que é a média das previsões das árvores individuais (para problemas de regressão) ou a classe que é a moda das classes (para problemas de classificação). A "aleatoriedade" no Random Forest vem de duas fontes principais:

- Bagging (Bootstrap Aggregating): Cada árvore na floresta é treinada em uma amostra bootstrap do conjunto de dados original. Uma amostra bootstrap é criada selecionando aleatoriamente, com reposição, um subconjunto de amostras do conjunto de dados original. Isso garante que cada árvore veja um conjunto de dados ligeiramente diferente.

- Seleção Aleatória de Features: Ao construir cada árvore, em cada nó, um subconjunto aleatório das features disponíveis é considerado para encontrar a melhor divisão. Isso impede que uma única feature dominante controle todas as árvores, incentivando a diversidade entre elas.

#### Escolha e Justificativa das Métricas

No contexto da predição de custos de frete, que é um problema de regressão, as métricas de avaliação são escolhidas para quantificar a diferença entre os valores de frete previstos pelo modelo e os valores reais. As métricas utilizadas neste projeto são:

- Erro Médio Absoluto (MAE - Mean Absolute Error): Mede a média dos erros absolutos entre as previsões e os valores reais. É uma métrica de fácil interpretação, pois representa o erro médio em unidades da variável alvo (Reais, neste caso). É robusta a outliers, pois não os penaliza tão severamente quanto o MSE/RMSE.

- Erro Quadrático Médio (MSE - Mean Squared Error): Mede a média dos quadrados dos erros. Penaliza erros maiores de forma mais significativa. Sua unidade é o quadrado da unidade da variável alvo, o que dificulta a interpretação direta.

- Raiz do Erro Quadrático Médio (RMSE - Root Mean Squared Error): É a raiz quadrada do MSE. Possui a mesma unidade da variável alvo, tornando-a mais interpretável que o MSE. Assim como o MSE, penaliza erros maiores, sendo útil quando grandes desvios são particularmente indesejáveis.

- R² (Coeficiente de Determinação): Indica a proporção da variância na variável dependente que é previsível a partir das variáveis independentes. Varia de 0 a 1 (ou pode ser negativo para modelos muito ruins), onde 1 indica que o modelo explica toda a variância dos dados. É uma medida da qualidade do ajuste do modelo.

A escolha dessas métricas é justificada pela necessidade de ter uma compreensão abrangente do desempenho do modelo na predição de valores contínuos. O MAE oferece uma visão clara do erro médio absoluto, o RMSE destaca a penalidade para erros maiores e o R² fornece uma medida da capacidade explicativa do modelo. Juntas, essas métricas permitem avaliar tanto a precisão das previsões quanto a capacidade do modelo de capturar a variabilidade dos dados de frete, o que é crucial para a tomada de decisões financeiras e operacionais no projeto Freta AI.

#### Otimização de Hiperparâmetros

A otimização de hiperparâmetros é fundamental para maximizar o desempenho do modelo Random Forest. O script utiliza a biblioteca optuna para realizar essa otimização, que é uma ferramenta de otimização de hiperparâmetros automática e de código aberto. O Optuna emprega estratégias de busca eficientes, como o algoritmo Tree-structured Parzen Estimator (TPE), para explorar o espaço de hiperparâmetros de forma inteligente.

Os principais hiperparâmetros do RandomForestRegressor que são tipicamente otimizados incluem:

- n_estimators: O número de árvores na floresta. Um número maior geralmente melhora o desempenho, mas aumenta o tempo de computação.

- max_depth: A profundidade máxima de cada árvore. Controla a complexidade da árvore e ajuda a prevenir o overfitting.

- min_samples_split: O número mínimo de amostras necessárias para dividir um nó interno. Valores maiores podem suavizar o modelo e reduzir o overfitting.

- min_samples_leaf: O número mínimo de amostras que devem estar em um nó folha. Garante que cada folha tenha um número mínimo de amostras, evitando que o modelo aprenda ruído nos dados.

- max_features: O número de features a serem consideradas ao procurar a melhor divisão. Pode ser um número inteiro, float (fração), "auto", "sqrt" ou "log2".

#### Explicabilidade do Modelo

A explicabilidade de um modelo de Random Forest, embora não seja tão direta quanto a de uma regressão linear, pode ser abordada através de algumas técnicas:

Feature Importance (Importância das Features): O Random Forest intrinsecamente calcula a importância de cada feature. Isso é feito medindo a redução média na impureza (ou erro) que cada feature proporciona em todas as árvores da floresta. Features com maior importância são aquelas que mais contribuem para a precisão das previsões do modelo. Isso ajuda a identificar quais variáveis são mais relevantes para a predição do custo de frete.

No projeto Freta AI, a Feature Importance é uma ferramenta valiosa para entender quais fatores (e.g., distancia_rota, Quantidade de Carga 01, Valor Sem ICMS) são os mais influentes na determinação do custo do frete. Isso pode guiar futuras análises de dados e decisões de negócio.

#### Pipeline de Pré-processamento

O pipeline de pré-processamento de dados é uma sequência de etapas aplicadas aos dados brutos antes de serem alimentados ao modelo. Um pipeline bem definido garante que os dados estejam no formato correto e que o modelo possa aprender de forma eficaz. No script fornecido, o pipeline de pré-processamento inclui as seguintes etapas:

Carregamento de Dados: Os dados são carregados a partir de um módulo loader ou diretamente de um arquivo CSV (CTE-22-23-24(in).csv).

Seleção de Features Numéricas: Apenas as colunas com tipos de dados numéricos são inicialmente consideradas como features. O target (Valor Total da Prestação do Serviço ou Valor CT-e) é separado.

Tratamento de Valores Infinitos e Ausentes (NaN): Valores infinitos (np.inf, -np.inf) são substituídos por np.nan. Em seguida, os valores np.nan são preenchidos com a mediana de suas respectivas colunas. Isso é crucial para evitar erros no treinamento do modelo e garantir a robustez a dados incompletos.

Remoção de Features com Variância Zero (VarianceThreshold): Features que não variam (ou seja, têm a mesma valor para todas as amostras) são removidas. Essas features não fornecem informações úteis para o modelo e podem ser descartadas para reduzir a dimensionalidade e o ruído.

Escalonamento de Dados (StandardScaler): Os dados numéricos são padronizados usando StandardScaler. Isso transforma os dados para que tenham média zero e desvio padrão um. O escalonamento é importante para muitos algoritmos de machine learning, incluindo o Random Forest, pois garante que features com diferentes escalas não dominem o processo de treinamento.

Divisão Treino/Teste: Os dados são divididos em conjuntos de treinamento e teste (train_test_split) para avaliar o desempenho do modelo em dados não vistos, com uma proporção de 80% para treino e 20% para teste (test_size=0.2).

#### Pontos Fortes e Limitações

Alta Precisão: Geralmente oferece alta precisão em uma ampla variedade de tarefas de classificação e regressão.

- Redução de Overfitting: A combinação de múltiplas árvores de decisão treinadas em subconjuntos aleatórios de dados e features ajuda a reduzir o overfitting, tornando o modelo mais robusto.

- Lida com Dados Não Lineares: Não faz suposições sobre a linearidade da relação entre features e target, sendo eficaz em problemas com relações complexas.

- Robustez a Outliers e Ruído: A natureza ensemble do algoritmo o torna menos sensível a outliers e ruído nos dados, pois o erro de uma única árvore é compensado pelas outras.

- Tratamento de Missing Values: Pode lidar com valores ausentes (embora o pré-processamento no script já os trate).

- Importância de Features: Fornece uma medida da importância relativa de cada feature, o que é útil para a interpretabilidade e seleção de features.

- Paralelizável: O treinamento de cada árvore é independente, o que permite a paralelização do processo, acelerando o treinamento em máquinas com múltiplos núcleos.

---

#### 4.4.2.3 XGBoost

O XGBoost Regressor é um algoritmo de aprendizado de máquina supervisionado baseado em árvores de decisão, amplamente reconhecido pela sua alta performance em problemas de regressão com dados tabulares. Ele utiliza a técnica de boosting, na qual várias árvores simples são treinadas de forma sequencial e cada uma busca corrigir os erros cometidos pelas anteriores, resultando em um modelo final mais robusto e preciso. Diferente de métodos lineares, o XGBoost consegue capturar relações complexas e não lineares entre as variáveis, além de oferecer mecanismos de regularização que reduzem o risco de overfitting. No contexto deste projeto, o modelo é empregado para prever o valor do frete a partir de variáveis como distância, tonelada, data e valores, fornecendo estimativas confiáveis que apoiam a negociação de contratos e o planejamento estratégico da logística da Atvos.

##### Escolha e Justificativa das Métricas

Para avaliar o desempenho do modelo XGBoost, foram selecionadas as seguintes métricas:

1. **MAE (Mean Absolute Error):**

   - Métrica principal escolhida para otimização do modelo
   - Representa o erro médio absoluto em reais
   - Facilmente interpretável pelo negócio
   - Menos sensível a outliers que o MSE/RMSE

2. **RMSE (Root Mean Square Error):**

   - Penaliza erros maiores devido ao termo quadrático
   - Importante para identificar desvios significativos
   - Útil para comparação com outros modelos da literatura

3. **R² (Coeficiente de Determinação):**
   - Indica o percentual da variância explicada pelo modelo
   - Facilita a comunicação com stakeholders não técnicos
   - Permite comparação direta entre diferentes modelos

##### Otimização de Hiperparâmetros

O modelo XGBoost foi otimizado utilizando **RandomizedSearchCV** com as seguintes configurações:

- **Número de iterações:** 20
- **Método de validação:** 3-fold cross validation
- **Métrica de otimização:** negative_mean_absolute_error

Range de hiperparâmetros explorados:

```python
{
    'n_estimators': [100, 200, 300],
    'max_depth': [3, 5, 7, 10],
    'learning_rate': [0.01, 0.05, 0.1, 0.2],
    'subsample': [0.6, 0.8, 1.0],
    'colsample_bytree': [0.6, 0.8, 1.0],
    'reg_alpha': [0, 0.1, 1],
    'reg_lambda': [1, 2, 5]
}
```

##### Resultados e Métricas

Após a otimização, o modelo XGBoost alcançou os seguintes resultados:

**MAE: R$ 171886.12**
**RMSE: R$ 229189.27**
**R²: 0.3450**

##### Explicabilidade do Modelo

O XGBoost oferece explicabilidade nativa através da importância das features. As 5 variáveis mais relevantes para as predições foram:

1. Tipo de Medida 01_PESO REAL (8.03%)
2. CALCARIO ITAU DOLO FILLER GR- ITM (7.23%)
3. GESSO (6.86%)
4. GESSO AGRICOLA (6.68%)
5. CALCARIO ITAU DOLO PO GR PRT (5.71%)

Esta análise de importância permite:

- Identificar os principais drivers de custo do frete
- Orientar a coleta de dados prioritários
- Sugerir pontos de otimização operacional

##### Pipeline de Preprocessamento

O modelo utiliza um pipeline robusto que inclui:

- StandardScaler para variáveis numéricas
- OneHotEncoder para variáveis categóricas
- Tratamento de outliers via IQR
- Imputação de valores ausentes

##### Pontos Fortes e Limitações

**Pontos Fortes:**

- Capaz de capturar relações não-lineares
- Robusto a outliers e dados ausentes
- Oferece explicabilidade nativa
- Pipeline integrado e reprodutível

**Limitações:**

- R² relativamente baixo (0.3450)
- Complexidade computacional maior que modelos lineares
- Necessidade de grande volume de dados para treinamento efetivo

---

## 4.4.3. Conclusão sobre modelos

A análise consolidada das métricas e visualizações mostra que:

- **Regressão Linear:** modelo baseline, incapaz de lidar com complexidade do frete.
- **Random Forest:** robusto, baixo erro absoluto, R² perfeito, captura padrões não-lineares.
- **XGBoost:** capacidade de modelar relações complexas, mas apresenta R² e MAE inferiores aos da Random Forest.

**Decisão:**  
O **XGBoost** é o modelo recomendado para a predição de custos de frete. Ele combina precisão, capacidade de generalização e explicabilidade (feature importance). A Regressão Linear permanece como referência, enquanto o Random Forest Regressor pode ser explorado para testes futuros ou ajustes finos.

### 4.5. Avaliação

A solução final desenvolvida para o projeto Freta AI consiste em um modelo preditivo baseado no algoritmo **XGBoost Regressor**, que demonstrou ser a escolha mais adequada para prever custos de frete inbound com horizonte de 6 a 12 meses. O modelo alcançou um MAE de R$ 171.886,12, RMSE de R$ 229.189,27 e R² de 0,345, métricas que, embora modestas em termos absolutos, representam um avanço significativo considerando a alta volatilidade do mercado de fretes.

A escolha do XGBoost alinha-se diretamente com o entendimento do negócio identificado na Seção 4.1. Conforme a análise SWOT demonstrou, a principal fraqueza da Atvos é a vulnerabilidade nos custos logísticos, com grandes variações de preços ao longo do ano. O XGBoost foi selecionado por sua capacidade comprovada de capturar relações não-lineares complexas entre variáveis como sazonalidade, tipo de produto e volume transportado - fatores críticos identificados nas 5 Forças de Porter como influenciadores diretos do poder de barganha no mercado de fretes.

Para Carolina, nossa persona de Analista de Logística, o modelo oferece previsões quantificadas que permitem estimar orçamentos futuros com margem de erro conhecida. A feature importance do XGBoost revelou que "Tipo de Medida 01_PESO REAL" (8,03%) e produtos específicos como "CALCARIO ITAU DOLO FILLER" (7,23%) são os principais drivers de custo, fornecendo insights acionáveis para suas decisões de contratação. Já para Dagoberto, Gestor de Operações, o modelo possibilita o alinhamento entre decisões logísticas e planejamento estratégico através de previsões de longo prazo, reduzindo a exposição da empresa a oscilações sazonais identificadas na análise exploratória.

**Plano de Contingência**

Reconhecendo que o modelo pode falhar em situações atípicas, estabelecemos um plano estruturado de contingência. Quando o erro percentual médio ultrapassar 40% em uma janela de 30 dias, o sistema emitirá alertas automáticos recomendando revisão manual das previsões. Em casos onde o R² cair abaixo de 0,20 em validações mensais, o sistema reverterá temporariamente para um modelo baseline de média móvel ajustada por sazonalidade histórica. Para eventos extraordinários como greves, mudanças regulatórias ou crises econômicas, está prevista intervenção humana com override manual das previsões e recalibração emergencial do modelo. O monitoramento contínuo incluirá dashboards com métricas atualizadas semanalmente, detecção de drift através do teste Kolmogorov-Smirnov e retreino trimestral com dados atualizados.

**Explicabilidade do Modelo**

Apesar de ser um modelo ensemble, o XGBoost oferece explicabilidade através da análise de importância das features. As cinco variáveis mais influentes identificadas foram tipos de medida e produtos específicos, representando conjuntamente mais de 35% da importância total. Isso confirma que a complexidade do frete não está apenas na distância ou volume, mas na interação entre tipo de produto, forma de medição e características específicas da carga. Para aumentar a transparência, implementamos visualizações que mostram como cada variável contribui para as previsões, permitindo que os usuários compreendam a lógica por trás dos valores estimados.

**Verificação das Hipóteses**

As hipóteses levantadas na Seção 4.2.3 foram verificadas através dos resultados do modelo e análises complementares:

A **hipótese de sazonalidade mensal** foi confirmada. O modelo capturou padrões claros de variação mensal, com concentração de valores mais altos no segundo e terceiro trimestres, coincidindo com o período de safra de outras commodities que competem por transporte. Os gráficos de distribuição temporal validaram essa observação, mostrando picos consistentes entre março e agosto.

A **hipótese sobre diferenças entre produtos** também foi confirmada. Gesso apresentou variação mínima nos custos, sugerindo contratos fixos ou rotas padronizadas, enquanto calcário demonstrou alta dispersão de valores. O fato de múltiplas variações de calcário aparecerem entre as features mais importantes do modelo corrobora que cada tipo de produto possui dinâmica própria de precificação.

A **hipótese do impacto regional** foi parcialmente confirmada. Embora as visualizações mostrem clara diferença na distribuição de custos entre estados como SP, GO e MT, as variáveis de UF não aparecem entre as mais importantes do modelo. Isso sugere que o impacto regional pode estar sendo capturado indiretamente através de outras variáveis correlacionadas, como tipo de produto predominante em cada região.

A **hipótese sobre a relação volume-custo** foi confirmada através da importância da variável "Quantidade de Carga 01" e sua interação não-linear com o custo final. O modelo identificou economias de escala, com custos unitários reduzindo significativamente para cargas acima de 25 toneladas.

**Conclusão**

O modelo XGBoost representa uma solução robusta e alinhada às necessidades da Atvos. Embora o R² de 0,345 possa parecer limitado, é importante contextualizar que o mercado de fretes é influenciado por fatores externos voláteis não completamente capturáveis nos dados disponíveis - desde variações no preço do diesel até decisões políticas sobre infraestrutura. O verdadeiro valor do modelo reside em fornecer direcionamento estratégico baseado em dados, transformando a vulnerabilidade logística identificada na análise SWOT em oportunidade de otimização através de decisões antecipadas e informadas. Com o plano de contingência estabelecido e mecanismos de explicabilidade implementados, a solução está preparada para agregar valor sustentável às operações logísticas da Atvos.

## <a name="c5"></a>5. Conclusões e Recomendações

### 5.1. Resumo dos Resultados e Recomendações

Esta seção consolida os principais resultados obtidos na fase de análise e modelagem, e formaliza as recomendações para a implementação estratégica e ética do modelo preditivo de custo de frete.

#### 5.1.1. Principais Resultados

A análise dos dados e o desenvolvimento do modelo preditivo confirmaram que o valor final do frete é determinado por um conjunto de variáveis-chave, permitindo a quantificação de seu impacto:

- **Sazonalidade:** Foi identificada uma variação temporal nos custos, com o **2º e 3º trimestres** concentrando fretes de valores mais elevados. Este padrão sugere que a demanda e a complexidade logística aumentam em períodos intermediários do ano.
- **Tipo de Produto:** A natureza da carga é um preditor significativo de custo. O **Gesso** apresenta custos de transporte com baixa variabilidade, sugerindo uma logística baseada em contratos de valor fixo. O **Calcário**, por outro lado, exibe alta dispersão de valores, sendo fortemente influenciado por fatores dinâmicos como distância e volume.
- **Localização Geográfica (UF de Destino):** O destino da entrega impacta diretamente o custo. Estados com grande volume logístico, como **São Paulo (SP) e Goiás (GO)**, mostram alta variabilidade nos preços. Outros, como **Mato Grosso (MT)**, apresentam uma distribuição de custos mais contida.

#### 5.1.2. Recomendações Formais para Utilização do Modelo

Recomenda-se a integração do modelo como uma ferramenta de suporte à decisão nas operações logísticas e financeiras, seguindo as diretrizes abaixo.

**Uso Estratégico:**

1.  **Orçamentação e Planejamento:** Utilizar as predições do modelo para antecipar picos de custo sazonais, permitindo um planejamento orçamentário mais preciso e a negociação antecipada com transportadoras.
2.  **Gestão de Contratos:** Avaliar a competitividade dos contratos de frete de valor fixo comparando-os com as predições de custo do mercado fornecidas pelo modelo.
3.  **Otimização de Malha Logística:** Analisar as previsões de custo por rota para identificar oportunidades de otimização, como a consolidação de cargas ou a prospecção de parceiros logísticos em regiões de alto custo.

**Uso Operacional:**

1.  **Cotação Dinâmica:** Integrar o modelo ao processo de cotação para o transporte de **Calcário**, fornecendo estimativas de custo mais rápidas e precisas.
2.  **Controle de Custos:** Empregar o modelo para sinalizar potenciais desvios de custo antes da contratação do frete, permitindo ações corretivas em tempo hábil.

#### 5.1.3. Recomendações sobre Impacto Humano e Uso Ético

A implementação de um modelo preditivo para a tomada de decisões afeta diretamente os indivíduos envolvidos na cadeia logística. É fundamental que seu uso seja pautado por diretrizes éticas e estratégicas.

**Impacto sobre Parceiros de Transporte (Motoristas e Transportadoras):**

- **Diretriz de Negociação Justa:** O modelo deve funcionar como uma **ferramenta de referência de mercado**, não como um instrumento para fixar preços de forma unilateral. A compressão excessiva das margens pode levar à precarização do serviço e comprometer a segurança.
- **Transparência:** A comunicação com os parceiros deve enfatizar que a ferramenta busca a eficiência mútua, valorizando a qualidade e a confiabilidade do serviço prestado.

**Impacto sobre a Equipe Interna (Analistas de Logística e Negociadores):**

- **Modelo como Ferramenta de Apoio:** O modelo deve ser apresentado como um recurso que **aumenta a capacidade analítica** da equipe, não como um substituto para o conhecimento técnico e a experiência humana.
- **Capacitação:** É essencial investir em treinamentos para que os colaboradores saibam utilizar o modelo, interpretar seus resultados e, principalmente, identificar cenários em que o julgamento profissional deve prevalecer sobre a sugestão algorítmica.

## <a name="attachments"></a>Anexos

### Análise e teste de normalidade das variáveis quantitativas

Nesta subseção se concentra na análise e preparação de variáveis quantitativas para modelagem de dados. Começaremos com a análise de normalidade, usando testes estatísticos e visualizações como histogramas para determinar se as variáveis seguem uma distribuição normal. Em seguida, discutiremos o escalonamento (padronização ou normalização) dessas variáveis, uma etapa crucial para garantir que todas tenham a mesma escala, o que é fundamental para o bom desempenho de muitos algoritmos de aprendizado de máquina.

### Variáveis Quantitativas Selecionadas

- **Valor Total da Prestação do Serviço**
- **Valor total da carga**
- **Quantidade de Carga 01**

Essas variáveis foram escolhidas porque estão diretamente relacionadas ao custo e volume transportado, impactando a tomada de decisão em relação ao momento mais econômico para a execução do frete.

---

**a) Hipóteses**

H₀ (hipótese nula): a variável segue distribuição normal.

H₁ (hipótese alternativa): a variável não segue distribuição normal.

**b) Nível de significância**

Nível de significância (α): 0,05 (5%).

Regra de decisão:

Se p ≥ 0,05 → não rejeita H₀ (evidências de normalidade).

Se p < 0,05 → rejeita H₀ (não segue distribuição normal).

**c) Teste de Normalidade**

O teste de normalidade escolhido foi o Shapiro-Wilk, por ser considerado um dos mais robustos e sensíveis para detectar desvios da normalidade em variáveis quantitativas. Sua hipótese nula assume que os dados seguem uma distribuição normal, permitindo a avaliação direta por meio do valor-p. Como a base de dados possui grande quantidade de observações, o teste se torna bastante rigoroso, identificando desvios mesmo sutis da normalidade. Por esse motivo, a análise foi complementada com histogramas e a comparação entre média e mediana, de forma a reforçar ou relativizar os resultados do teste estatístico.

**Hipótese do teste:**

**Hipótese nula (H₀)**: a variável segue uma distribuição normal.

**Hipótese alternativa (H₁)**: a variável não segue uma distribuição normal.

**Critério de decisão**: se o valor-p > 0,05 → não rejeitamos H₀ (dados compatíveis com normalidade). Se o valor-p ≤ 0,05 → rejeitamos H₀ (dados não seguem normalidade).

| Variável                            | p-valor | Conclusão                          |
| :---------------------------------- | ------: | ---------------------------------- |
| Valor Total da Prestação do Serviço |     0.0 | Não segue normalidade (rejeita H₀) |
| Valor total da carga                |     0.0 | Não segue normalidade (rejeita H₀) |
| Quantidade de Carga 01              |     0.0 | Não segue normalidade (rejeita H₀) |

**d) Histogramas e resultados dos testes estatísticos de normalidade**

<div align="center"> <sub> Analise de Histogramas de variaveis</sub>

![](/assets/graficos/valor-total-prestacao.png)
<br>

![](/assets/graficos/valor-total-carga.png)
<br>

![](/assets/graficos/quant-carga.png)
<br>
<sup> Fonte: Autoral, 2025</sup> </div> <br>

A análise descritiva, conduzida através da visualização dos histogramas, permitiu concluir que as variáveis analisadas não aderem a uma distribuição normal. Este desvio é evidenciado pela assimetria observada nas distribuições, bem como pela diferença notável entre os valores da média e da mediana. Tal observação é crucial, pois sugere a necessidade de utilizar testes estatísticos não paramétricos ou transformações de dados para garantir a validade das inferências futuras.

**e) Comparação entre a média com a mediana de cada variável e resultados dos testes estatísticos de normalidade**

Valor Total da Prestação de Serviço:

Média = 5.459,75 | Mediana = 5.183,06
A média está bastante próxima da mediana, indicando que a distribuição dos dados é aproximadamente simétrica. Essa proximidade sugere que a variável pode se aproximar de uma distribuição normal, embora seja necessário confirmar essa hipótese por meio de testes formais de normalidade.

Valor Total da Carga:

Média = 6.107,44 | Mediana = 4.100,18
Neste caso, a média é significativamente maior que a mediana, evidenciando uma assimetria positiva (distribuição à direita). A presença de valores extremos elevados ("outliers") eleva a média em relação à mediana, indicando que a distribuição se desvia da normalidade, o que geralmente é confirmado pelos testes estatísticos de normalidade.

Quantidade de Carga 01:

Média = 40.464,25 | Mediana = 45.525,00
Aqui, a média é menor que a mediana, caracterizando uma assimetria negativa (distribuição à esquerda). Valores muito baixos puxam a média para baixo, reforçando a evidência de que a distribuição não segue um padrão normal, conforme os testes estatísticos aplicados.

Conclusão:
A comparação entre média e mediana fornece insights iniciais sobre a simetria das distribuições. Variáveis com médias próximas às medianas tendem a se aproximar da normalidade, enquanto grandes discrepâncias indicam assimetria e possível presença de outliers, aspectos confirmados pelos testes de normalidade. Essas análises são fundamentais para orientar a escolha de métodos estatísticos adequados e modelagens preditivas confiáveis.

### Escalonamento (Padronização ou normalização) nas variáveis quantitativas.

**a) Tipo de Escalonamento e Justificativa**

- **Valor Total da Prestação do Serviço → RobustScaler**  
  Foi aplicado devido à presença de possíveis outliers (valores extremos de frete que poderiam distorcer a escala). O RobustScaler utiliza a mediana e o intervalo interquartil, o que reduz a influência desses valores na padronização. Entretanto, reconhece-se que tais extremos também podem conter informações logísticas relevantes — como situações de frete atípico ou demandas excepcionais — que poderiam ser analisadas em estudos complementares.

- **Valor total da carga → StandardScaler**  
  A variável "Valor total da carga" foi escalonada pela padronização clássica (Z-score), que utiliza média e desvio padrão para centralizar os valores em torno de 0 com variância unitária. Embora o teste de normalidade realizado no Item 1 tenha indicado que a distribuição não segue a normal, a escolha pelo StandardScaler se justifica porque o objetivo não era normalizar a distribuição, mas sim padronizar a escala da variável. Esse procedimento é especialmente importante em algoritmos que são sensíveis à magnitude dos dados, como métodos baseados em distância (ex.: KNN, SVM) ou regressões regulares, garantindo que variáveis em escalas diferentes não tenham influência desproporcional no modelo.

- **Quantidade de Carga 01 → MinMaxScaler (0–1)**  
  Utilizado porque os valores possuem grande amplitude (de dezenas a dezenas de milhares). A normalização MinMax permite trazer todos os valores para a mesma escala (0 a 1), mantendo a proporcionalidade original.

---

**b) Estatísticas Descritivas Utilizadas**

Os dados estatísticos calculados sobre o **conjunto de dados completo** foram:

| Variável                            |   min |    max |    média | σ (populacional) |
| :---------------------------------- | ----: | -----: | -------: | ---------------: |
| Valor Total da Prestação do Serviço |  5.83 |  13390 |  5894.79 |          2201.92 |
| Valor total da carga                |     0 | 392546 |  4611.27 |          3765.65 |
| Quantidade de Carga 01              | 39.06 |  74380 | 43627.90 |          7655.30 |

---

**c) Equações do Escalonamento**

- **Valor Total da Prestação do Serviço (RobustScaler):**  
  \[
  x' = \frac{x - 5431.45}{3290.31}
  \]

- **Valor total da carga (StandardScaler):**  
  \[
  z = \frac{x - 4611.27}{3765.65}
  \]

- **Quantidade de Carga 01 (MinMaxScaler 0–1):**  
  \[
  x\_{norm} = \frac{x - 39.06}{74380.00 - 39.06}
  \]

---

**d) Histogramas das três variáveis**

### Histogramas da variável "Valor Total da Prestação de Serviço"

![](/assets/escalonamento/hist-before-valor-total-da-prestacao-do-servico.png)
<br>

![](/assets/escalonamento/hist-after-valor-total-da-prestacao-do-servico.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

---

### Histogramas da variável "Valor Total da Carga"

![](/assets/escalonamento/hist-before-valor-total-da-carga.png)
<br>

![](/assets/escalonamento/hist-after-valor-total-da-carga.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

---

### Histogramas da variável "Quantidade de Carga"

![](/assets/escalonamento/hist-before-quantidade-de-carga-01.png)
<br>

![](/assets/escalonamento/hist-after-quantidade-de-carga-01.png)
<sup> Fonte: Autoral, 2025</sup> </div> <br>

---

**e) Tabelas Comparativas dos Dados**

#### 10 primeiros registros – **Originais**

| Valor Total da Prestação do Serviço | Valor total da carga | Quantidade de Carga 01 |
| ----------------------------------: | -------------------: | ---------------------: |
|                             6288.08 |              3930.47 |                  47070 |
|                             6412.32 |              3866.97 |                  48000 |
|                             6457.74 |              3866.97 |                  48340 |
|                             5630.66 |              3851.79 |                  48150 |
|                             6424.34 |              3846.99 |                  48090 |
|                             5825.28 |              6076.29 |                  47360 |
|                             5168.90 |              6028.82 |                  46990 |
|                             5838.81 |              6090.40 |                  47470 |
|                             5795.76 |              6045.50 |                  47120 |
|                             5849.88 |              6101.94 |                  47560 |

#### 10 primeiros registros – **Escalonados**

| Valor Total da Prestação do Serviço | Valor total da carga | Quantidade de Carga 01 |
| ----------------------------------: | -------------------: | ---------------------: |
|                            0.260349 |            -0.180792 |               0.632638 |
|                            0.298109 |            -0.197655 |               0.645148 |
|                            0.311913 |            -0.197655 |               0.649722 |
|                           0.0605444 |            -0.201686 |               0.647166 |
|                            0.301762 |            -0.202961 |               0.646359 |
|                            0.119694 |             0.389049 |               0.636539 |
|                          -0.0797949 |             0.376443 |               0.631562 |
|                            0.123806 |             0.392796 |               0.638019 |
|                            0.110722 |             0.380872 |               0.633311 |
|                            0.127170 |             0.395861 |               0.639230 |

---

## <a name="c6"></a>6. Referências

[1] ATVOS. Sobre a empresa. Disponível em: https://atvos.com/a-empresa/sobre-a-empresa/. Acesso em: 5 ago. 2025.

[2] UNICA. Atvos encerra safra com emissão de 2,4 milhões de CBIOs. São Paulo: União da Indústria de Cana-de-Açúcar, 1 set. 2021. Disponível em: https://unica.com.br/noticias/atvos-emissao-de-cbios/. Acesso em: 5 ago. 2025.

[3] EUMED.NET; FGV AGRO. Publicações sobre o agronegócio. 2011; 2025. Disponível em: https://agro.fgv.br/publicacoes. Acesso em: 5 ago. 2025.

[4] RAÍZEN. Sobre a Raízen. 2025. Disponível em: https://www.raizen.com.br/sobre-a-raizen. Acesso em: 5 ago. 2025.

[5] AGROLINK; COPERSUCAR. Quem somos. 2024; 2025. Disponível em: https://www.copersucar.com.br/quem-somos/. Acesso em: 5 ago. 2025.

[6] BONIN, R.; CUSTÓDIO, L. EUA ameaçam sobretaxar etanol do Brasil em retaliação a imposto de Lula. Veja, 2025. Disponível em: https://veja.abril.com.br/economia/eua-ameacam-sobretaxar-etanol-do-brasil-em-retaliacao-a-imposto-de-lula. Acesso em: 5 ago. 2025.

[7] UNICA; GUSSI. Releases e notícias do setor sucroenergético. 2025. Disponível em: https://unica.com.br/sala-de-imprensa/releases. Acesso em: 5 ago. 2025.

[8] MORDOR INTELLIGENCE. Brazil Sugarcane Market. 2024. Disponível em: https://www.mordorintelligence.com/industry-reports/brazil-sugarcane-market. Acesso em: 5 ago. 2025.

[9] JORNALCANA. Portal de notícias do setor sucroenergético. 2010. Disponível em: https://www.jornalcana.com.br/. Acesso em: 5 ago. 2025.

[10] SCIMAGO INSTITUTIONS RANKINGS. Anuário estatístico da ANP. 2012. Disponível em: https://www.gov.br/anp/pt-br/centrais-de-conteudo/publicacoes/anuario-estatistico. Acesso em: 5 ago. 2025.

[11] FGV AGRO. Publicações sobre o agronegócio. 2025. Disponível em: https://agro.fgv.br/publicacoes. Acesso em: 5 ago. 2025.

[12] CUSTÓDIO, L. EUA ameaçam sobretaxar etanol do Brasil em retaliação a imposto de Lula. Veja, 2025. Disponível em: https://veja.abril.com.br/economia/eua-ameacam-sobretaxar-etanol-do-brasil-em-retaliacao-a-imposto-de-lula. Acesso em: 5 ago. 2025.