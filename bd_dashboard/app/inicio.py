import streamlit as st
import sys
import os

# 1. Configuração da página (DEVE ser o primeiro comando Streamlit)
st.set_page_config(
    page_title="Prontuário Ágil - Dashboard",
    page_icon="🏥",
    layout="wide",
)

sys.path.insert(0, os.path.dirname(__file__))
from db import get_connection, execute_read

# ==========================================
# 2. SISTEMA DE AUTENTICAÇÃO CENTRALIZADO
# ==========================================
if "autenticado" not in st.session_state:
    st.session_state.autenticado = False

if not st.session_state.autenticado:
    # Cria colunas para centralizar o formulário no meio da tela
    _, col_login, _ = st.columns([1, 1.5, 1])
    
    with col_login:
        st.write("") 
        st.write("")
        st.markdown("<h1 style='text-align: center;'>🏥 Prontuário Ágil</h1>", unsafe_allow_html=True)
        
        # Container com borda para o formulário
        with st.container(border=True):
            st.markdown("<h3 style='text-align: center; margin-top: 0;'>🔒 Acesso Restrito</h3>", unsafe_allow_html=True)
            
            usuario = st.text_input("Usuário", placeholder="Digite admin")
            senha = st.text_input("Senha", type="password", placeholder="Digite admin123")
            
            # Botão destacado que ocupa toda a largura do container
            botão_entrar = st.button("Entrar", type="primary", use_container_width=True)

            if botão_entrar:
                if usuario == "admin" and senha == "admin123":
                    st.session_state.autenticado = True
                    st.success("Acesso autorizado!")
                    st.rerun()
                else:
                    st.error("Usuário ou senha incorretos.")
                    
    st.stop() # Bloqueia o resto do código se não estiver logado

# ==========================================
# 3. SEU DASHBOARD (Só roda se autenticado)
# ==========================================
st.title("Prontuário Ágil — Dashboard de Gestão")
st.markdown("Sistema de gestão de clínica médica com análise de dados públicos do CNES/DataSUS.")

st.divider()

try:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        cursor.fetchone()
    st.success("Conectado ao banco de dados MySQL")
except Exception as e:
    st.error(f"Erro ao conectar ao banco: {e}")
    st.stop()

col1, col2, col3, col4 = st.columns(4)

with col1:
    total_pacientes = execute_read("SELECT COUNT(*) as total FROM paciente")[0]["total"]
    st.metric("Pacientes", total_pacientes)

with col2:
    total_medicos = execute_read("SELECT COUNT(*) as total FROM medico")[0]["total"]
    st.metric("Médicos", total_medicos)

with col3:
    total_agendamentos = execute_read("SELECT COUNT(*) as total FROM agendamento WHERE status != 'CANCELADO'")[0]["total"]
    st.metric("Agendamentos Ativos", total_agendamentos)

with col4:
    total_prontuarios = execute_read("SELECT COUNT(*) as total FROM prontuario")[0]["total"]
    st.metric("Prontuários", total_prontuarios)

st.divider()
st.markdown("### Navegação")
st.markdown("""
Use o menu lateral para acessar:
- **Pacientes** — Cadastro e gestão de pacientes
- **Médicos** — Cadastro, gestão e horários disponíveis
- **Agendamentos** — Reserva e confirmação de consultas
- **Prontuários** — Registro clínico dos atendimentos
- **Análise CNES** — Dados públicos e estatísticas
""")