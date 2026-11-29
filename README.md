# Delivery Routing & Scheduling com Programação Dinâmica - Stock.io

Número da Lista: 4<br>
Conteúdo da Disciplina: Programação Dinâmica (PD)<br>

## Alunos

| Foto | Nome | Matrícula |
| :---: | :--- | ---: |
| ![Johnnatan Salles](https://github.com/jsalless.png?size=100) | **Johnnatan Salles** | 241011330 |
| ![Julia Gabriella](https://github.com/juliagabriellafs.png?size=100) | **Julia Gabriella** | 241036142 |

## Sobre

Este projeto foi desenvolvido para a disciplina de **Projeto de Algoritmos (PA) - 2026.2**, com foco na aplicação prática do paradigma de **Programação Dinâmica (Dynamic Programming)** em um cenário real de logística, planejamento e roteamento de entregas.

A aplicação continua evoluindo o ecossistema da plataforma **stock.io**, construído ao longo das entregas anteriores (Grafos, Algoritmos Gulosos e Dividir e Conquistar). Nesta entrega foram integrados dois algoritmos de Programação Dinâmica:

1. **Mochila 0/1 (0/1 Knapsack Problem):** Adaptado como **Carregamento do Veículo**. Cada transporte do entregador (a pé, bike, moto ou carro) possui uma capacidade máxima de carga, e cada pedido possui um peso e um valor. O algoritmo escolhe, entre os pedidos disponíveis, a combinação de **maior valor total que cabe no veículo**, em tempo $O(n \cdot W)$.
2. **_(Algoritmo do Johnnatan — seção em desenvolvimento)_**

Como suporte e continuidade do ecossistema:
- **Scheduling to Minimize Lateness (EDF):** Define a ordem de entrega dos pedidos carregados com base nos prazos limites;
- **Selecting Breakpoints (Algoritmo do Caminhoneiro):** Identifica paradas necessárias para recarga conforme a autonomia do veículo;
- **Counting Inversions** e **Closest Pair of Points:** Avaliação da fila manual e localização de entregas gêmeas (Dividir e Conquistar);
- **Dijkstra** e **Bellman-Ford:** Motores de caminho mínimo para traçado contínuo da malha viária e cálculo de distâncias.

---

## Screenshots

![Card de Carregamento do Veículo](assets/mochila_card.png)

*Figura 1: Card de Carregamento do Veículo com a bike (8 kg) — a PD carrega os pedidos #103, #104 e #106 (7,9 kg) e alcança R$ 3.747,90, deixando de fora o tênis e o teclado.*

![Comparativo entre veículos](assets/mochila_veiculos.png)

*Figura 2: O mesmo lote de pedidos carregado a pé (3 kg) e de carro (150 kg) — cada capacidade gera uma solução ótima diferente.*

![Carga usada como lote](assets/mochila_lote.png)

*Figura 3: Botão "Usar Carga como Lote" — os pedidos carregados passam a compor o lote que segue para a agenda (Minimize Lateness).*

![Agenda e rota dos pedidos carregados](assets/mochila_agenda.png)

*Figura 4: Após "Otimizar Agenda", os pedidos carregados pela mochila são ordenados pelo Minimize Lateness (EDF) e a rota em cadeia é traçada no mapa — a mochila decide o que levar e o EDF decide em que ordem entregar.*

![Implementação da tabela OPT](assets/mochila_codigo.png)

*Figura 5: Implementação da tabela OPT(i, w) bottom-up e do traceback que recupera os pedidos escolhidos.*

![Log da PD no terminal](assets/mochila_terminal.png)

*Figura 6: Log didático no terminal do backend — amostra da tabela OPT(i, w) e decisão do traceback para cada pedido.*

![Testes automatizados](assets/mochila_testes.png)

*Figura 7: Suíte de testes da mochila, incluindo a comparação com força bruta em 200 lotes aleatórios.*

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
    - `Mochila 0/1 (Knapsack)` — Carregamento do Veículo
    - `Bellman-Ford` — menor caminho na malha viária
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

Como no Weighted Interval Scheduling, considera-se o último pedido $i$: ele está ou não está na solução ótima. Porém, saber apenas *quais pedidos* já foram considerados não basta — é preciso saber **quanto de capacidade ainda resta**. Por isso o subproblema ganha uma variável a mais:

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

1. **Pesos inteiros:** a PD indexa a tabela pela capacidade, então os pesos precisam ser inteiros. Os pesos em kg são convertidos para **unidades de 100 g** (1,2 kg → 12 unidades). Com a bike (8 kg), a tabela tem $7 \times 81$ posições;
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

#### Integração com o Fluxo de Entregas

A mochila decide **o que levar** e o Minimize Lateness decide **em que ordem entregar**:

1. O entregador escolhe o transporte e clica em **Calcular Carga Ideal**;
2. O frontend envia os pedidos para `POST /api/load/knapsack`;
3. O card exibe o valor carregado, o peso utilizado, a ocupação do veículo e a situação de cada pedido;
4. Em **Usar Carga como Lote**, os pedidos carregados passam a compor o lote;
5. Em **Otimizar Agenda**, o lote segue para o Minimize Lateness (EDF) e para o traçado da rota em cadeia.

#### Comparativo entre Veículos (Pedidos de Demonstração)

| Transporte | Pedidos carregados | Peso utilizado | Valor carregado |
| :--- | :--- | :---: | :---: |
| A pé (3 kg) | #101, #102, #103 | 2,8 kg | R$ 3.048,90 |
| Bike (8 kg) | #103, #104, #106 | 7,9 kg | R$ 3.747,90 |
| Moto (20 kg) | #101, #102, #103, #104, #106 | 10,2 kg | R$ 4.897,80 |
| Carro (150 kg) | Todos | 32,2 kg | R$ 6.147,80 |

#### Logs no Terminal (Rastreamento Didático)

O backend imprime no terminal uma amostra da tabela $OPT(i, w)$ e a decisão do traceback para cada pedido:

```text
------ MOCHILA 0/1 - CARREGAMENTO DO VEICULO (PROGRAMACAO DINAMICA) ------
Transporte: bike | Capacidade: 8.0 kg (80 unidades de 100 g)
Pedidos analisados: 6 | Tabela OPT: 7 x 81
--------------------------------------------------------------------------
Tabela OPT(i, w) [amostra de colunas, w em kg]:
i \ w            0.0       1.1       2.3       3.4       4.6       5.7       6.9       8.0
0  vazio        0.00      0.00      0.00      0.00      0.00      0.00      0.00      0.00
1  #101         0.00      0.00    499.90    499.90    499.90    499.90    499.90    499.90
2  #102         0.00    650.00   1149.90   1149.90   1149.90   1149.90   1149.90   1149.90
3  #103         0.00   1899.00   2549.00   3048.90   3048.90   3048.90   3048.90   3048.90
4  #104         0.00   1899.00   2549.00   3048.90   3298.80   3298.80   3298.80   3298.80
5  #105         0.00   1899.00   2549.00   3048.90   3298.80   3298.80   3298.80   3298.80
6  #106         0.00   1899.00   2549.00   3048.90   3298.80   3298.80   3298.80   3747.90
--------------------------------------------------------------------------
Traceback (de OPT(n, W) ate OPT(0, w)):
  [ESCOLHIDO] Pedido #106: OPT(6, 80) = 3747.90 != OPT(5, 80) -> w = 15
  [DESCARTADO] Pedido #105: OPT(5, 15) = OPT(4, 15) = 2148.90
  [ESCOLHIDO] Pedido #104: OPT(4, 15) = 2148.90 != OPT(3, 15) -> w = 6
  [ESCOLHIDO] Pedido #103: OPT(3, 6) = 1899.00 != OPT(2, 6) -> w = 1
  [DESCARTADO] Pedido #102: OPT(2, 1) = OPT(1, 1) = 0.00
  [DESCARTADO] Pedido #101: OPT(1, 1) = OPT(0, 1) = 0.00
--------------------------------------------------------------------------
Pedidos carregados: #103, #104, #106
Peso utilizado: 7.9 kg de 8.0 kg
Valor total: R$ 3747.90
--------------------------------------------------------------------------
```

Como a tabela completa pode ter milhares de colunas (1.501 no carro), o log exibe colunas igualmente espaçadas, sempre incluindo $w = 0$ e $w = W$.

#### Validação e Testes

A suíte [`backend/tests/test_knapsack.py`](backend/tests/test_knapsack.py) cobre:
- Os resultados esperados para os pedidos de demonstração;
- Um caso em que o guloso "maior valor primeiro" falha (R$ 100) e a PD encontra o ótimo (R$ 120);
- **Comparação com força bruta** (todos os $2^n$ subconjuntos) em 200 lotes aleatórios;
- Casos de borda: lote vazio, transporte inválido, capacidade inválida, IDs duplicados, peso/valor negativo ou não numérico;
- O endpoint `/api/load/knapsack` via cliente de testes do FastAPI.

---

### 2. _(Algoritmo do Johnnatan)_

_Seção em desenvolvimento._

---

## Comparativo Teórico de Estratégias

| Algoritmo | Paradigma | Complexidade de Tempo | Complexidade de Espaço | Aplicação no Stock.io |
| :--- | :--- | :--- | :--- | :--- |
| **Mochila 0/1 (Knapsack)** | **Programação Dinâmica** | **$O(n \cdot W)$ (pseudo-polinomial)** | **$O(n \cdot W)$** | **Escolhe os pedidos de maior valor que cabem na capacidade de carga do veículo** |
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

#### _(Testando o algoritmo do Johnnatan)_
- _Seção em desenvolvimento._

---

## Vídeo de Apresentação

_Em breve._
