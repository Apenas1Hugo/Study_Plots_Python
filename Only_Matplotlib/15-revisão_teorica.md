Revisão teórica: integração entre SQLite e Pandas
Objetivo da aula
Compreender como os dados armazenados em um banco SQLite podem ser
consultados e transformados em um DataFrame do Pandas, além de entender
onde termina a responsabilidade do banco de dados e onde começa a
análise com Python.

1. O papel de cada tecnologia
   SQLite
   SQLite é um sistema de gerenciamento de banco de dados relacional
   (SGBD). Ele armazena informações em um arquivo, geralmente com extensão
   .db ou .sqlite.

Os dados são organizados em tabelas, compostas por:

- Colunas: definem os campos e os tipos de informação.
- Linhas: representam os registros armazenados.
- Chave primária: identifica cada registro de forma única.
- Consultas SQL: permitem inserir, consultar, atualizar e excluir
  dados.
  Exemplo de tabela movimentacoes:
  id data tipo valor

1 2026-01-05 ganho 3000
2 2026-01-08 gasto -1000
3 2026-01-12 gasto -450
O SQLite é responsável pela persistência: os dados continuam
armazenados no arquivo do banco mesmo depois que o programa Python é
encerrado.
Pandas
Pandas é uma biblioteca Python voltada à manipulação e análise de dados.

Sua estrutura mais conhecida é o DataFrame, uma estrutura tabular
bidimensional formada por linhas e colunas, semelhante a uma planilha ou
a uma tabela de banco de dados.

Com um DataFrame, podemos:

- Filtrar registros.
- Selecionar colunas.
- Agrupar informações.
- Calcular somas, médias e outras estatísticas.
- Tratar valores ausentes.
- Converter tipos de dados.
- Preparar informações para visualização.
  O Pandas trabalha com os dados carregados na memória do programa. Por si
  só, um DataFrame não substitui o banco de dados como mecanismo de
  armazenamento persistente.

2. Como as duas tecnologias trabalham juntas
   O fluxo básico é:
1. O Python estabelece uma conexão com o banco SQLite.
1. Uma consulta SQL seleciona os dados desejados.
1. O Pandas executa a consulta usando a conexão fornecida.
1. O resultado da consulta é convertido em um DataFrame.
1. O programa utiliza os recursos do Pandas para analisar os dados.
   Representação simplificada:
   Arquivo financas.db
   |
   v
   Tabela movimentacoes
   |
   v
   Consulta SQL (SELECT ...)
   |
   v
   pd.read_sql_query()
   |
   v
   DataFrame do Pandas
   |
   v
   Filtros, agrupamentos e cálculos
   A integração evita a necessidade de copiar manualmente os registros do
   banco para listas ou dicionários Python antes de criar um DataFrame.

1. Estabelecendo uma conexão com SQLite
   O Python possui o módulo sqlite3 na biblioteca padrão. Portanto, não é
   necessário instalar um pacote externo para realizar operações básicas
   com SQLite.
   import sqlite3

conexao = sqlite3.connect("financas.db")
sqlite3.connect() abre uma conexão com o banco indicado.

Pontos importantes:

- Se o arquivo existir, o Python poderá acessá-lo.
- Se o arquivo não existir, o SQLite normalmente criará um novo banco
  vazio.
- Por isso, um caminho ou nome incorreto pode levar à criação de um
  banco novo, em vez de acessar o banco esperado.
- A conexão deve ser encerrada quando não for mais necessária.
  O que é um cursor?
  Um cursor permite executar comandos SQL e recuperar os resultados dessas
  operações.
  cursor = conexao.cursor()

cursor.execute("SELECT \* FROM movimentacoes")
O cursor é útil para operações SQL executadas diretamente pelo
sqlite3, como criar tabelas, inserir registros e realizar consultas.

Entretanto, para carregar o resultado de uma consulta diretamente em um
DataFrame, o Pandas oferece funções próprias. 4. Transformando uma consulta SQL em DataFrame
A função central desta integração é:
df = pd.read_sql_query(
"SELECT \* FROM movimentacoes",
conexao
)
A função pd.read_sql_query() recebe principalmente:

- Consulta SQL: define quais dados serão recuperados.
- Conexão: informa ao Pandas qual banco deve executar a consulta.
  O resultado é um DataFrame.

Não é necessário criar o DataFrame manualmente, percorrer cada linha com
um loop ou converter o resultado em uma lista antes.
Selecionando colunas específicas
SELECT data, valor
FROM movimentacoes
Essa consulta retorna somente as colunas data e valor.
Filtrando registros no SQL
SELECT _
FROM movimentacoes
WHERE tipo = 'gasto'
A cláusula WHERE restringe os registros retornados pelo banco.
Ordenando os resultados
SELECT _
FROM movimentacoes
ORDER BY data ASC
ORDER BY organiza os registros pela coluna indicada. ASC representa
ordem crescente e DESC, ordem decrescente. 5. Filtrar no SQL ou no Pandas?
As duas abordagens são válidas, mas acontecem em momentos diferentes.
Filtro no SQL
df = pd.read_sql_query(
"SELECT \* FROM movimentacoes WHERE tipo = 'gasto'",
conexao
)
O banco seleciona os registros antes de enviá-los ao Pandas.
Filtro no Pandas
df_gastos = df[df["tipo"] == "gasto"]
Nesse caso, os registros já foram carregados no DataFrame. O Pandas cria
uma seleção com as linhas que atendem à condição.
Qual abordagem escolher?
Situação Abordagem recomendada
Recuperar somente algumas colunas SQL (SELECT)
Recuperar registros que atendem a uma condição SQL (WHERE)
Explorar ou testar filtros sobre dados já carregados Pandas
Agrupar, calcular e manipular os dados Pandas
Reduzir a quantidade de dados transferidos para a memória SQL

Uma regra prática: quando já sabemos exatamente quais registros
precisamos, filtrar no SQL pode evitar carregar dados desnecessários.
Quando os dados já estão no DataFrame e queremos explorá-los, os filtros
do Pandas são convenientes.

6. Entendendo o ciclo de vida da conexão
   Uma conexão precisa permanecer aberta enquanto for necessária para
   executar consultas.

Um fluxo tradicional é:
conexao = sqlite3.connect("financas.db")

df = pd.read_sql_query(
"SELECT \* FROM movimentacoes",
conexao
)

conexao.close()
Também podemos utilizar um gerenciador de contexto:
with sqlite3.connect("financas.db") as conexao:
df = pd.read_sql_query(
"SELECT \* FROM movimentacoes",
conexao
)
O with gerencia o encerramento da conexão ao sair do bloco. No SQLite,
ele também gerencia a transação: confirma alterações quando o bloco
termina com sucesso e realiza rollback quando ocorre uma exceção.

Atenção: with não significa apenas "fechar a conexão". Ele também
tem comportamento relacionado às transações. Para consultas simples,
esse padrão é conveniente; para operações mais complexas, é importante
compreender quando as alterações são confirmadas.

7. Tipos de dados: SQLite e Pandas
   Uma tabela SQLite pode armazenar valores com diferentes tipos, como
   INTEGER, REAL, TEXT e BLOB.

Ao carregar os dados, o Pandas interpreta os valores e atribui tipos às
colunas do DataFrame.

Exemplo:

Coluna SQLite Tipo comum no DataFrame
INTEGER int64
REAL float64
TEXT object ou str
Data armazenada como TEXT Geralmente object ou str

A interpretação exata depende dos valores retornados e de como a coluna
foi armazenada.
Atenção especial às datas
Uma data armazenada como texto, por exemplo "2026-01-05", não é
automaticamente uma data nativa em todos os casos.

Podemos converter a coluna no Pandas:
df["data"] = pd.to_datetime(df["data"])
Depois da conversão, podemos extrair informações como ano e mês:
df["ano"] = df["data"].dt.year
df["mes"] = df["data"].dt.month
Isso permite agrupar movimentações por período e realizar análises
temporais.

8. Inspecionando o DataFrame após a consulta
   Depois de carregar os dados, é importante verificar se o resultado está
   correto.
   df.head()
   Exibe os primeiros registros.
   df.info()
   Mostra informações sobre as colunas, tipos de dados e valores não nulos.
   df.describe()
   Apresenta estatísticas descritivas das colunas numéricas.
   df.columns
   Retorna os nomes das colunas.
   df.shape
   Retorna a quantidade de linhas e colunas.

Essas verificações ajudam a identificar problemas como colunas
inesperadas, tipos incorretos e consultas que retornaram menos registros
do que o esperado. 9. Cuidados importantes

1. Confirme o caminho do banco: um caminho incorreto pode criar um
   banco vazio.
2. Evite carregar dados desnecessários: selecione apenas as colunas
   e linhas necessárias quando possível.
3. Feche as conexões: não mantenha conexões abertas sem
   necessidade.
4. Verifique os tipos de dados: principalmente datas e valores
   numéricos.
5. Não confunda DataFrame com banco de dados: alterar um DataFrame
   não atualiza automaticamente a tabela SQLite.
6. Use parâmetros em consultas com valores variáveis: evite montar
   SQL concatenando diretamente dados recebidos do usuário.
   Exemplo de consulta parametrizada:
   df = pd.read_sql_query(
   "SELECT \* FROM movimentacoes WHERE tipo = ?",
   conexao,
   params=("gasto",)
   )
   O parâmetro é enviado separadamente da instrução SQL, ajudando a evitar
   problemas de segurança e erros na construção da consulta.

7. Resumo da integração
   Recurso Responsabilidade
   sqlite3.connect() Estabelece a conexão com o banco

conexao.cursor() Cria um cursor para executar
comandos SQL

cursor.execute() Executa um comando SQL

cursor.executemany() Executa um comando com vários
conjuntos de parâmetros

conexao.commit() Confirma alterações realizadas no
banco

conexao.close() Fecha a conexão

pd.read_sql_query() Executa uma consulta SQL e retorna um DataFrame

df.head() Visualiza os primeiros registros

df.info() Inspeciona tipos e valores não nulos

pd.to_datetime() Converte valores para datas

Ideia principal: SQLite armazena e consulta os dados; Pandas recebe os resultados em um DataFrame e oferece ferramentas para manipulação e análise.