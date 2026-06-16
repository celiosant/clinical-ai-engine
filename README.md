# 🏥 Motor de IA Clínica (Core API & Data Analytics)

![Python](https://img.shields.io/badge/Python-3.10-blue?style=flat-square&logo=python)
![Django](https://img.shields.io/badge/Django-Backend-092E20?style=flat-square&logo=django)
![Streamlit](https://img.shields.io/badge/Streamlit-Data_Viz-FF4B4B?style=flat-square&logo=streamlit)
![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1?style=flat-square&logo=mysql)
![Coverage](https://img.shields.io/badge/Coverage-90%25-brightgreen?style=flat-square)

## 📌 Sobre o Projeto
Este sistema é uma arquitetura de dados corporativa projetada para resolver um problema real identificado em dados públicos do CNES/DataSUS (Rio Grande do Norte): a má distribuição de profissionais de saúde e os gargalos no agendamento clínico.

O projeto estabelece uma fundação robusta de Engenharia de Software e Ingestão de Dados, preparando a infraestrutura para a futura integração de modelos de Inteligência Artificial voltados para a área da saúde.

**Desenvolvido como projeto de Engenharia de Software — UFRN.**
**Equipe:** Diego Ponte, Ankier, Célio, Guilherme.

---

## ⚙️ Arquitetura e Funcionalidades

O sistema é dividido em grandes módulos operacionais com papéis definidos:
* **Core API (Backend):** API REST protegida por JWT com controle rigoroso de acesso (Médicos vs. Pacientes).
* **Gestão de Prontuários Eletrônicos:** Registro seguro de notas clínicas, diagnósticos e prescrições.
* **Agendamento Autônomo:** Prevenção de colisões de agenda e controle de disponibilidade.
* **Data Dashboard:** Painel analítico construído com Streamlit, consumindo dados reais do CNES/DataSUS para visualização de métricas de saúde pública.

---

## 🚀 Roadmap de Inteligência Artificial e Dados
Com a pipeline de ingestão e a API já validadas, os próximos passos do núcleo focarão em algoritmos preditivos e LLMs:
- [ ] **Análise de Prontuários com RAG:** Implementação de um assistente integrado a LLMs para gerar resumos clínicos automáticos.
- [ ] **Previsão de No-Show:** Modelagem de Machine Learning para prever a probabilidade de comparecimento do paciente com base no histórico.
- [ ] **Clusterização e Segmentação:** Análise do banco de dados do CNES para segmentar regiões com maior déficit de especialidades.

---

## 🛠️ Tecnologias e Requisitos
* Python 3.10+ | pip
* Banco de Dados: SQLite (Padrão) ou MySQL 8.0+
* Docker + Streamlit (Para o módulo analítico)

---

## 💻 Instalação e Execução Local

### 1. Preparação do Ambiente da API
```bash
# Clonar o repositório
git clone [https://github.com/SEU_USUARIO/clinical-ai-engine.git](https://github.com/SEU_USUARIO/clinical-ai-engine.git)
cd clinical-ai-engine

# Criar e ativar o ambiente virtual
python -m venv .venv
source .venv/bin/activate   # Linux/Mac | No Windows: .venv\Scripts\activate

# Instalar dependências e rodar migrações
pip install -r requirements.txt
python manage.py migrate

# Popular banco com dados reais de demonstração
python manage.py criar_usuario_padrao
python manage.py popular_banco

# Iniciar o servidor
python manage.py runserver
