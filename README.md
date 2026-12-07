# Delivery Routing & Scheduling com Programação Dinâmica - Stock.io

Número da Lista: 4<br>
Conteúdo da Disciplina: Programação Dinâmica (PD)<br>

## Alunos

| Foto | Nome | Matrícula |
| :---: | :--- | ---: |
| ![Johnnatan Salles](https://github.com/jsalless.png?size=100) | **Johnnatan Salles** | 241011330 |
| ![Julia Gabriella](https://github.com/juliagabriellafs.png?size=100) | **Julia Gabriella** | 241036142 |

## Sobre

Este projeto foi desenvolvido para a disciplina de **Projeto de Algoritmos (PA) 2026.2**, com foco na aplicação prática do paradigma de **Programação Dinâmica (Dynamic Programming)** em um cenário real de logística, planejamento e roteamento de entregas.

A aplicação continua evoluindo o ecossistema da plataforma **Stock.io**, construído ao longo das entregas anteriores (Grafos, Algoritmos Gulosos e Dividir e Conquistar). Nesta entrega foram integrados dois algoritmos de Programação Dinâmica na tela **Calendário de Entregas & Agenda de Lotes**:

1. **Mochila 0/1 (0/1 Knapsack Problem):** adaptado como **Carregamento do Veículo**. Cada transporte do entregador (a pé, bike, moto ou carro) possui uma capacidade máxima de carga, e cada pedido possui um peso e um valor. O algoritmo escolhe, entre os pedidos disponíveis, a combinação de **maior valor total que cabe no veículo**, em tempo $O(n \cdot W)$.
2. **Sequence Alignment (Alinhamento de Sequências):** adaptado como **Auditoria de Rota**. Compara a sequência de entregas planejada pela agenda (EDF) com a sequência que o entregador realmente executou, calculando o **custo mínimo de edição** entre as duas e classificando cada parada como correta, trocada, pulada ou extra, em tempo $O(m \cdot n)$.

Os dois algoritmos se complementam no fluxo de entregas: a **mochila decide o que levar**, o **Minimize Lateness decide em que ordem entregar** e o **Sequence Alignment audita o que foi realmente feito**.

Como suporte e continuidade do ecossistema:
- **Scheduling to Minimize Lateness (EDF):** define a ordem de entrega dos pedidos carregados com base nos prazos limites;
- **Selecting Breakpoints (Algoritmo do Caminhoneiro):** identifica paradas necessárias para recarga conforme a autonomia do veículo;
- **Counting Inversions** e **Closest Pair of Points:** avaliação da fila manual e localização de entregas gêmeas (Dividir e Conquistar);
- **Dijkstra** e **Bellman-Ford:** motores de caminho mínimo para traçado contínuo da malha viária e cálculo de distâncias.

---

## Screenshots

![Tela inicial do Stock.io](assets/1-telaInicial.png)

*Figura 1: Tela inicial da plataforma Stock.io.*

### Mochila 0/1 (Carregamento do Veículo)

![Card de Carregamento do Veículo](assets/2-mochila-interface.png)

*Figura 2: Card de Carregamento do Veículo com a bike (8 kg). A PD carrega os pedidos #103, #104 e #106 (7,9 kg) e alcança R$ 3.747,90, deixando de fora o tênis e o teclado. O pedido #105 (22 kg) é marcado como "Excede o veículo".*

![Implementação da tabela OPT e do traceback](assets/3-mochila-codigo.png)

*Figura 3: Implementação da tabela OPT(i, w) bottom-up e do traceback que recupera os pedidos escolhidos.*

![Log da mochila no terminal](assets/4-mochila-terminal.png)

*Figura 4: Log didático no terminal do backend, com a amostra da tabela OPT(i, w) e a decisão do traceback para cada pedido.*

### Sequence Alignment (Auditoria de Rota)

![Auditoria de Rota](assets/5-alinhamento-interface.png)

*Figura 5: Auditoria de Rota após "Otimizar Agenda". A fila planejada pelo EDF era 104, 103, 106 e a sequência realizada foi 104, 101, 106. O alinhamento encontra custo 1 (uma troca: planejada #103, realizada #101), fidelidade de 66,7%, exibe a tabela de custos e destaca a parada trocada no mapa.*

![Implementação do Sequence Alignment](assets/6-alinhamento-codigo.png)

*Figura 6: Implementação da matriz de custos do alinhamento e do traceback que classifica cada posição.*

![Log do alinhamento no terminal](assets/7-alinhamento-terminal.png)

*Figura 7: Log no terminal do backend com as sequências planejada e realizada, a matriz de custos e o alinhamento resultante.*

### Terminais

![Frontend e backend em execução](assets/8-terminais.png)

*Figura 8: Frontend (Next.js) e backend (FastAPI) em execução simultânea.*

---

## Tecnologias Utilizadas

O projeto está dividido em duas partes principais:

### Frontend

- **Framework:** Next.js com React
- **Linguagem:** TypeScript
- **Estilização:** TailwindCSS
- **Mapas:** Leaflet / React-Leaflet
- **Geocodificação:** ViaCEP + OpenStreetMap/Nominatim
- **Malha viária:** OpenStreetMap / Overpass API

### Backend

- **Framework:** FastAPI
- **Linguagem:** Python 3.11+
- **ORM:** Prisma
- **Banco de Dados:** PostgreSQL / Supabase
- **Algoritmos Implementados:**
  - **Programação Dinâmica:**
    - `Mochila 0/1 (Knapsack)`: Carregamento do Veículo
    - `Sequence Alignment`: Auditoria de Rota
    - `Bellman-Ford`: menor caminho na malha viária
  - **Dividir e Conquistar:** Counting Inversions e Closest Pair of Points
  - **Algoritmos Gulosos:** Scheduling to Minimize Lateness (EDF) e Selecting Breakpoints
  - **Grafos / Menor Caminho:** Dijkstra

---

## Funcionalidades e Algoritmos de Programação Dinâmica

### 1. Mochila 0/1 (Carregamento do Veículo)

No **Calendário de Entregas & Agenda de Lotes**, o entregador precisa decidir **quais pedidos levar** antes de decidir **em que ordem entregá-los**. Cada veículo tem um limite de carga, e nem sempre todos os pedidos cabem. Levar os pedidos errados significa deixar de entregar mercadoria de maior valor na mesma viagem.

Para resolver esse problema foi implementado o algoritmo da **Mochila 0/1 por Programação Dinâmica** em [`backend/app/algoritmos/knapsack.py`](backend/app/algoritmos/knapsack.py).

#### Fundamentação Teórica

Dado um conjunto de $n$ pedidos, em que o pedido $i$ possui peso $w_i > 0$ e valor $v_i > 0$, e um veículo com capacidade $W$, queremos escolher um subconjunto $S$ de pedidos que:

$$
\text{maximize} \sum_{i \in S} v_i \quad \text{sujeito a} \quad \sum_{i \in S} w_i \leq W
$$

O termo **0/1** indica que cada pedido entra inteiro ou não entra (não é possível levar meio pedido).

#### Por que um algoritmo guloso não resolve?

Na versão **fracionária** da mochila, escolher sempre o item de maior razão valor/peso é ótimo. Na versão **0/1**, nenhuma regra gulosa é sempre ótima. Com os pedidos de demonstração do sistema e a bike (8 kg):

| Estratégia | Pedidos escolhidos | Peso | Valor |
| :--- | :--- | :---: | :---: |
| Guloso por maior razão valor/peso | #103, #102, #101, #104 | 3,7 kg | R$ 3.298,80 |
| **Programação Dinâmica (ótimo)** | **#103, #104, #106** | **7,9 kg** | **R$ 3.747,90** |

O guloso enche o veículo de itens "eficientes" e pequenos e depois não consegue mais encaixar o monitor (#106, 6,5 kg). A PD percebe que vale mais abrir mão do tênis e do teclado para levar o monitor.

#### Subproblema e Recorrência

Como no Weighted Interval Scheduling, considera-se o último pedido $i$: ele está ou não está na solução ótima. Porém, saber apenas *quais pedidos* já foram considerados não basta, é preciso saber também **quanto de capacidade ainda resta**. Por isso o subproblema ganha uma variável a mais:

$$
OPT(i, w) = \text{maior valor usando apenas os pedidos } 1, \dots, i \text{ com capacidade } w
$$

$$
OPT(i, w) =
\begin{cases}
0 & \text{se } i = 0 \\
OPT(i-1, w) & \text{se } w_i > w \\
\max\big(OPT(i-1, w),\; v_i + OPT(i-1, w - w_i)\big) & \text{caso contrário}
\end{cases}
$$

- **Não levar o pedido $i$:** o valor é o melhor possível com os $i-1$ pedidos anteriores e a mesma capacidade;
- **Levar o pedido $i$:** ganha-se $v_i$ e a capacidade restante para os demais cai para $w - w_i$.

A tabela é preenchida **bottom-up**, linha por linha, e a resposta é $OPT(n, W)$.

#### Traceback (Recuperando os Pedidos Escolhidos)

A tabela fornece apenas o **valor** ótimo. Para descobrir **quais pedidos** foram escolhidos, percorre-se a tabela de trás para frente a partir de $OPT(n, W)$:

- Se $OPT(i, w) = OPT(i-1, w)$, o pedido $i$ **não** foi escolhido;
- Caso contrário, ele foi escolhido e a capacidade restante passa a ser $w - w_i$.

Esse passo custa apenas $O(n)$.

#### Complexidade

- **Tempo:** $O(n \cdot W)$ para preencher a tabela + $O(n)$ para o traceback;
- **Espaço:** $O(n \cdot W)$ para a tabela.

O algoritmo é **pseudo-polinomial**: o tempo depende do **valor numérico** da capacidade $W$, e não apenas da quantidade de pedidos. Dobrar a capacidade do veículo dobra o tamanho da tabela, mesmo com os mesmos pedidos. Por esse motivo o backend limita a capacidade aceita a 1.000 kg.

#### Adaptação ao Sistema

1. **Pesos inteiros:** a PD indexa a tabela pela capacidade, então os pesos precisam ser inteiros. Os pesos em kg são convertidos para **unidades de 100 g** (1,2 kg equivale a 12 unidades). Com a bike (8 kg), a tabela tem $7 \times 81$ posições;
2. **Peso de cada pedido:** soma de `quantidade × peso do produto` para todos os itens do pedido (campo `weightKg` retornado em `/api/orders`);
3. **Valor de cada pedido:** valor total do pedido (`totalPrice`);
4. **Capacidade de carga por transporte:**

| Transporte | Capacidade de carga | Unidades (100 g) |
| :--- | :---: | :---: |
| A pé | 3 kg | 30 |
| Bike | 8 kg | 80 |
| Moto | 20 kg | 200 |
| Carro | 150 kg | 1.500 |

5. **Classificação dos pedidos no resultado:**
   - **Carregado:** faz parte da solução ótima;
   - **Fora da carga:** caberia sozinho no veículo, mas não compensa na combinação ótima;
   - **Excede o veículo:** é mais pesado que a capacidade total do transporte.

#### Comparativo entre Veículos (Pedidos de Demonstração)

| Transporte | Pedidos carregados | Peso utilizado | Valor carregado |
| :--- | :--- | :---: | :---: |
| A pé (3 kg) | #101, #102, #103 | 2,8 kg | R$ 3.048,90 |
| Bike (8 kg) | #103, #104, #106 | 7,9 kg | R$ 3.747,90 |
| Moto (20 kg) | #101, #102, #103, #104, #106 | 10,2 kg | R$ 4.897,80 |
| Carro (150 kg) | Todos | 32,2 kg | R$ 6.147,80 |

#### Endpoint

`POST /api/load/knapsack` recebe os pedidos (`id`, `weightKg`, `totalPrice`) e o transporte (ou uma capacidade em kg) e retorna os pedidos carregados, os que ficaram de fora, os que excedem o veículo, o valor total, o peso utilizado, a ocupação e o tamanho da tabela. O terminal do backend imprime uma amostra da tabela $OPT(i, w)$ e a decisão do traceback para cada pedido (Figura 4). Como a tabela completa pode ter milhares de colunas (1.501 no carro), o log exibe colunas igualmente espaçadas, sempre incluindo $w = 0$ e $w = W$.

#### Validação e Testes

A suíte [`backend/tests/test_knapsack.py`](backend/tests/test_knapsack.py) cobre:
- Os resultados esperados para os pedidos de demonstração;
- Um caso em que o guloso "maior valor primeiro" falha (R$ 100) e a PD encontra o ótimo (R$ 120);
- **Comparação com força bruta** (todos os $2^n$ subconjuntos) em 200 lotes aleatórios;
- Casos de borda: lote vazio, transporte inválido, capacidade inválida, IDs duplicados, peso ou valor negativo ou não numérico;
- O endpoint `/api/load/knapsack` via cliente de testes do FastAPI.

---

### 2. Sequence Alignment (Auditoria de Rota)

Depois que a agenda é otimizada, o sistema sabe **em que ordem** as entregas deveriam acontecer. Na prática, o entregador pode inverter paradas, pular uma entrega ou incluir uma parada que não estava no plano. Comparar as duas listas posição a posição não basta: uma única parada extra no começo deslocaria todas as demais e faria a rota parecer completamente errada.

Para medir essa diferença de forma justa foi implementado o **Sequence Alignment por Programação Dinâmica** em [`backend/app/algoritmos/sequence_alignment.py`](backend/app/algoritmos/sequence_alignment.py).

#### Fundamentação Teórica

Dadas a sequência planejada $X = x_1, x_2, \dots, x_m$ (fila EDF) e a sequência realizada $Y = y_1, y_2, \dots, y_n$, um **alinhamento** é um emparelhamento entre posições das duas sequências, sem cruzamentos. Cada posição pode ser:

- **Correta (match):** $x_i = y_j$, custo 0;
- **Trocada (swapped):** $x_i$ emparelhado com $y_j$ diferente, custo $\alpha$ (troca);
- **Pulada (skipped):** $x_i$ planejado e não realizado, custo $\delta$ (lacuna);
- **Extra:** $y_j$ realizado sem estar no plano, custo $\delta$ (lacuna).

O objetivo é encontrar o alinhamento de **custo mínimo**. Por padrão, $\delta = 1$ e $\alpha = 1$.

#### Subproblema e Recorrência

$$
OPT(i, j) = \text{custo mínimo para alinhar } x_1, \dots, x_i \text{ com } y_1, \dots, y_j
$$

$$
OPT(i, j) = \min
\begin{cases}
\alpha_{x_i y_j} + OPT(i-1, j-1) \\
\delta + OPT(i-1, j) \\
\delta + OPT(i, j-1)
\end{cases}
$$

com os casos base $OPT(i, 0) = i \cdot \delta$ e $OPT(0, j) = j \cdot \delta$, em que $\alpha_{x_i y_j} = 0$ se $x_i = y_j$ e $\alpha$ caso contrário.

- **Diagonal:** emparelha $x_i$ com $y_j$ (match ou troca);
- **Cima:** a parada planejada $x_i$ foi pulada;
- **Esquerda:** a parada realizada $y_j$ é extra.

A matriz é preenchida **bottom-up** e o custo mínimo de edição é $OPT(m, n)$.

#### Traceback (Classificando as Paradas)

A partir de $OPT(m, n)$, o algoritmo volta pela matriz verificando de qual célula veio o valor ótimo: diagonal com IDs iguais (match), diagonal com custo de troca (swapped), esquerda (extra) ou cima (skipped). Ao final, a lista é invertida para ficar na ordem da rota. Esse passo custa $O(m + n)$.

#### Score de Fidelidade

O custo de edição é normalizado pelo pior caso possível para as duas sequências:

$$
\text{fidelidade} = 100 \cdot \left(1 - \frac{OPT(m, n)}{|m - n| \cdot \delta + \min(m, n) \cdot \min(\alpha, 2\delta)}\right)
$$

No exemplo da Figura 5 (planejada 104, 103, 106 e realizada 104, 101, 106), o custo mínimo é 1 de um máximo de 3, resultando em **66,7%** de fidelidade.

#### Complexidade

- **Tempo:** $O(m \cdot n)$ para preencher a matriz + $O(m + n)$ para o traceback;
- **Espaço:** $O(m \cdot n)$ para a matriz de custos.

#### Integração com o Fluxo de Entregas

1. Após **Otimizar Agenda**, a seção **Auditoria de Rota · Sequence Alignment** aparece abaixo da fila EDF;
2. O entregador informa os IDs da sequência realizada, separados por vírgula (um ID repetido registra uma visita repetida);
3. O frontend envia a fila planejada e a realizada para `POST /api/schedule/sequence-alignment`;
4. A tela exibe a fidelidade, o custo mínimo, as contagens de puladas, extras e trocas, a lista de divergências e a tabela de custos;
5. No mapa da cadeia de entregas, as paradas são destacadas pela legenda **Pulada**, **Troca** e **Extra**.

#### Endpoint

`POST /api/schedule/sequence-alignment` recebe `plannedOrderIds`, `actualOrderIds`, `gapCost` (padrão 1) e `swapCost` (padrão 1) e retorna a matriz de custos, o alinhamento, o custo de edição, o custo máximo, o score de fidelidade e as contagens por tipo. Custos menores que 1 são rejeitados com erro 422. O terminal do backend imprime as sequências, a matriz e o alinhamento (Figura 7).

---

## Comparativo Teórico de Estratégias

| Algoritmo | Paradigma | Complexidade de Tempo | Complexidade de Espaço | Aplicação no Stock.io |
| :--- | :--- | :--- | :--- | :--- |
| **Mochila 0/1 (Knapsack)** | **Programação Dinâmica** | **$O(n \cdot W)$ (pseudo-polinomial)** | **$O(n \cdot W)$** | **Escolhe os pedidos de maior valor que cabem na capacidade de carga do veículo** |
| **Sequence Alignment** | **Programação Dinâmica** | **$O(m \cdot n)$** | **$O(m \cdot n)$** | **Audita a rota realizada frente à fila planejada, identificando trocas, paradas puladas e extras** |
| **Bellman-Ford** | Programação Dinâmica / Grafos | $O(V \cdot E)$ | $O(V)$ | Menor caminho viário com suporte a custos diferenciados |
| **Count Inversions** | Dividir e Conquistar | $O(n \log n)$ | $O(n)$ | Avalia desvio da fila manual frente à ordem EDF ideal e calcula risco de atraso |
| **Closest Pair of Points** | Dividir e Conquistar | $O(n \log n)$ | $O(n)$ | Encontra par de entregas fisicamente mais próximas para despacho conjunto |
| **Minimize Lateness** | Algoritmo Ambicioso (Greed) | $O(n \log n)$ | $O(n)$ | Ordena a fila de referência minimizando o atraso máximo ($L_{\max}$) |
| **Selecting Breakpoints** | Algoritmo Ambicioso (Greed) | $O(n)$ | $O(1)$ | Determina pontos de recarga em rota individual com veículo elétrico |
| **Dijkstra** | Algoritmo Ambicioso / Grafos | $O((V + E) \log V)$ | $O(V)$ | Traçado viário de menor caminho entre pontos consecutivos |

---

## Instalação e Execução

### 1. Clonando o repositório

```bash
git clone https://github.com/projeto-de-algoritmos-2026/G7_Programacao_Dinamica_PA-26.2.git
cd G7_Programacao_Dinamica_PA-26.2
```

### 2. Configurando o Backend (FastAPI)

Navegue até a pasta `backend`:

```bash
cd backend
```

#### Crie e ative o ambiente virtual

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### Instale as dependências e gere o cliente do Prisma

```bash
pip install -r requirements.txt
prisma generate
```

#### Inicie o servidor do Backend

```bash
uvicorn app.main:app --reload --port 8000
```

- API Base: [http://localhost:8000](http://localhost:8000)
- Swagger Interativo: [http://localhost:8000/docs](http://localhost:8000/docs)

> Se o banco de dados não estiver disponível, o backend inicia em **modo de demonstração** com pedidos fictícios, suficiente para testar todos os algoritmos.

#### Executando a Suíte de Testes Automatizados

```bash
python -m unittest discover -s tests -v
```

Apenas os testes da mochila:

```bash
python -m unittest tests.test_knapsack -v
```

---

### 3. Configurando o Frontend (Next.js)

Abra outro terminal e navegue até a pasta `frontend`:

```bash
cd frontend
npm install
npm run dev
```

A aplicação estará disponível em [http://localhost:3000](http://localhost:3000).

---

## Uso do Sistema

### Credenciais de Teste

- **Entregador:** `mauricioentregador@gmail.com` | **Senha:** `mauricio123@`
- **Cliente:** `mauricio@gmail.com` | **Senha:** `mauricio123@`

---

### Como Testar os Algoritmos no Sistema Web

1. Faça login na plataforma como **entregador**.
2. Acesse a tela **Calendário de Entregas & Agenda de Lotes** (`/delivery/batchOrder`).

#### Testando a Mochila 0/1 (Carregamento do Veículo)
- Em **Parâmetros do Lote**, escolha o transporte (a pé, bike, moto ou carro).
- No card **Carregamento do Veículo**, confira a capacidade de carga e clique em **Calcular Carga Ideal**.
- O sistema envia os pedidos para o endpoint `/api/load/knapsack` e exibe:
  - O valor total carregado e o peso utilizado em relação à capacidade;
  - A barra de ocupação do veículo;
  - A situação de cada pedido: **Carregado**, **Fora da carga** ou **Excede o veículo**.
- Troque o transporte e calcule novamente para comparar as soluções ótimas.
- Clique em **Usar Carga como Lote** e depois em **Otimizar Agenda** para ordenar a entrega dos pedidos carregados (Minimize Lateness) e traçar a rota no mapa.
- No terminal do backend, acompanhe a tabela $OPT(i, w)$ e o traceback.

#### Testando o Sequence Alignment (Auditoria de Rota)
- Com a agenda otimizada, localize a seção **Auditoria de Rota · Sequence Alignment** abaixo da fila EDF.
- Em **Sequência realizada**, informe os IDs na ordem em que as entregas foram feitas (ex.: `104, 101, 106`) e clique em **Auditar Sequência**.
- O sistema envia as duas sequências para o endpoint `/api/schedule/sequence-alignment` e exibe:
  - A fidelidade da rota e o custo mínimo de edição;
  - As quantidades de paradas puladas, extras e trocadas, com a lista de divergências;
  - A tabela de custos em **Exibir tabela de custos**.
- No mapa, confira as paradas destacadas como **Pulada**, **Troca** ou **Extra**.
- No terminal do backend, acompanhe a matriz de custos e o alinhamento.

---

## Vídeo de Apresentação

[![Vídeo de apresentação](https://img.youtube.com/vi/cNTAB3Stow4/0.jpg)](https://youtu.be/cNTAB3Stow4)

Link: [https://youtu.be/cNTAB3Stow4](https://youtu.be/cNTAB3Stow4)
