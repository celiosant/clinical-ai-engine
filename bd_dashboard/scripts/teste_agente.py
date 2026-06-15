from langchain_community.utilities import SQLDatabase
from langchain_groq import ChatGroq
from langchain_community.agent_toolkits import create_sql_agent

# 1. Conexão com o Banco de Dados
mysql_uri = "mysql+pymysql://root:admin123@127.0.0.1:3306/clinica_db"
db = SQLDatabase.from_uri(mysql_uri)

# 2. Instanciar o LLM via Groq (Agora usando o modelo mais recente)
sua_chave = "cachorrocaramelo"

llm = ChatGroq(
    model="llama-3.3-70b-versatile", # <-- Modelo atualizado!
    temperature=0, 
    api_key=sua_chave
)

# 3. Criar o Agente Especialista em SQL
agente = create_sql_agent(
    llm=llm,
    db=db,
    agent_type="tool-calling",
    verbose=True
)

# 4. O Teste de Fogo
pergunta = "Quantos estabelecimentos de saúde existem no município de NATAL?"
print(f"Pergunta: {pergunta}\n")

resposta = agente.invoke({"input": pergunta})

print("\n==================================")
print(f"Resposta Final: {resposta['output']}")
print("==================================")