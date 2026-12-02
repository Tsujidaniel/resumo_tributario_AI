Esse repo serve apenas como estudo e treinos na área de IA e python. 

Com o objetivo principal sendo o uso no campo prático. Neste caso, uma função do python coletará os dados da informação prestada pela URL informada no hardcode (site senado). A IA local e paga, deverá resumir o conteúdo de forma detalhada e oferecendo exemplos práticos

# Um bom exemplo de resposta:
## Modelo gpt-5.4-mini:
### O que o site está dizendo, em linguagem simples
O texto fala sobre um estudo da **IFI (Instituição Fiscal Independente)**, ligada ao Senado, que analisou **quanto poderia ser a alíquota da CBS** — um novo tributo federal da reforma tributária.
### 1) O que é a CBS?
A **CBS (Contribuição sobre Bens e Serviços)** é um imposto federal que vai substituir parte da tributação atual sobre consumo, dentro da reforma tributária.
Em termos simples:
- ela será cobrada sobre bens e serviços;
- faz parte da simplificação do sistema tributário;
- começará a valer em **2027**.
### 2) Qual é a dúvida principal?
O Senado precisa definir qual será a **alíquota de referência** da CBS, ou seja, o percentual base que vai ser usado para calcular o imposto.
A IFI fez simulações para ajudar os senadores nessa decisão.
### 3) O que a IFI analisou?
A nota técnica da IFI estudou dois pontos principais:
### a) Cenários sem isenções fiscais
A IFI simulou o que aconteceria se a CBS **não tivesse tantas isenções, benefícios ou exceções**.
A lógica é simples:
- **menos isenções** = mais base de arrecadação;
- **mais base de arrecadação** = **alíquota pode ser menor** para arrecadar o mesmo valor.
### b) Hiato de conformidade
Esse nome parece complicado, mas a ideia é esta:
> é a diferença entre o que o governo **deveria arrecadar** e o que **de fato arrecada**.
Exemplo simples:
- se, pela teoria, o governo deveria arrecadar R$ 100;
- mas só arrecada R$ 85;
- o hiato de conformidade é de R$ 15.
Isso pode acontecer por:
- sonegação;
- inadimplência;
- falhas de fiscalização;
- dificuldades de cumprimento da lei.
### 4) Qual foi a conclusão mais importante?
A IFI indica que, dependendo das hipóteses usadas:
- a alíquota da CBS pode ficar **abaixo da estimativa do TCU**, que é de **11,3%**;
- isso ocorre principalmente se houver **menos isenções fiscais**;
- mas o resultado também depende de quanto o governo consegue reduzir o chamado hiato de conformidade.

-------------------------------
## Agora pelo modelo gemma4:26b, rodando localmente:
A **CBS (Contribuição sobre Bens e Serviços)** é um dos novos impostos que surgirão com a Reforma Tributária. Ela vai substituir impostos que já existem hoje (como o PIS e a COFINS) e será de competência da União (Governo Federal). Ela deve começar a valer em **2027**.
### 2. O Dilema: Quanto cobrar? (Alíquota vs. Isenções)
O grande desafio dos senadores é definir a **alíquota** (a porcentagem que será aplicada sobre o preço dos produtos e serviços). 
Existe uma relação matemática direta aqui: **Quanto mais isenções o governo der, maior terá que ser a alíquota para compensar.**
#### 💡 Exemplo para facilitar:
Imagine que o governo precisa arrecadar **R$ 1.000,00** para manter os hospitais e escolas.
*   **Cenário A (Sem isenções):** Se todos pagarem imposto, o governo pode cobrar uma taxa de **10%**.
*   **Cenário B (Com muitas isenções):** Se o governo decidir que "setor de educação" e "setor de saúde" não pagam nada (isencão), ele só terá o restante dos setores para cobrar. Para conseguir os mesmos **R$ 1.000,00**, ele terá que aumentar a taxa para, digamos, **15%** nos setores que sobraram.
**O que a IFI diz:** Se o governo não der isenções (Cenário A), o imposto pode ser menor do que os 11,3% que o TCU (Tribunal de Contas da União) estimou.
### 3. O "Hiato de Conformidade" (O dinheiro que "some")
Este é um termo técnico que assusta, mas o conceito é simples. O **hiato de conformidade** é a diferença entre o que o governo **deveria** arrecadar (se todo mundo pagasse tudo certinho) e o que ele **realmente** consegue arrecadar (devido à sonegação, erros ou fraudes).
#### 💡 Exemplo para facilitar:
Pense em uma conta de restaurante.
*   O valor total da conta é **R$ 100,00**.
*   Se alguns clientes "esquecem" de pagar o couvert ou sonegam o valor do serviço, o restaurante recebe apenas **R$ 90,00**.
*   Esses **R$ 10,00** de diferença são o **"hiato de conformidade"**.
**Por que isso importa para o estudo?**
Se a IFI perceber que o Brasil tem um "hiato" (sonegação) muito grande, ela avisará aos senadores: *"Olha, vocês precisam aumentar a alíquota, porque muita gente não vai pagar o que deve, e o governo vai ficar com falta de dinheiro"*.
