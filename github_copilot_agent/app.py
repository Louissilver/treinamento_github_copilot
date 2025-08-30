"""
Gerenciador de Tarefas Simples
------------------------------
Aplicativo Streamlit para adicionar, listar e marcar tarefas como concluídas.

Como executar:
1. Instale o Streamlit: pip install streamlit
2. Execute: streamlit run app.py
"""

import streamlit as st

# Função para inicializar a lista de tarefas na sessão
if "tarefas" not in st.session_state:
    st.session_state["tarefas"] = []

st.title("Gerenciador de Tarefas")

# Seção para adicionar tarefas
st.header("Adicionar Nova Tarefa")
# Inicializa o valor do campo se não existir
if "input_tarefa" not in st.session_state:
    st.session_state["input_tarefa"] = ""


tarefa_nome = st.text_input("Nome da tarefa", key="input_tarefa")
adicionar = st.button("Adicionar Tarefa")

if adicionar and st.session_state["input_tarefa"]:
    st.session_state["tarefas"].append(
        {"nome": st.session_state["input_tarefa"], "concluida": False}
    )
    st.success(f"Tarefa '{st.session_state['input_tarefa']}' adicionada!")

# Seção para listar tarefas
st.header("Lista de Tarefas")
if not st.session_state["tarefas"]:
    st.info("Nenhuma tarefa adicionada ainda.")
else:
    for idx, tarefa in enumerate(st.session_state["tarefas"]):
        col1, col2 = st.columns([0.1, 0.9])
        with col1:
            concluida = st.checkbox("", value=tarefa["concluida"], key=f"check_{idx}")
        with col2:
            nome = tarefa["nome"]
            if concluida:
                st.markdown(f"<s>{nome}</s>", unsafe_allow_html=True)
            else:
                st.write(nome)
        # Atualiza status da tarefa
        st.session_state["tarefas"][idx]["concluida"] = concluida


# -------------------
# Funções auxiliares
# -------------------
def adicionar_tarefa(nome):
    """
    Adiciona uma nova tarefa à lista.
    Args:
        nome (str): Nome da tarefa.
    """
    st.session_state["tarefas"].append({"nome": nome, "concluida": False})


def listar_tarefas():
    """
    Retorna a lista de tarefas.
    Returns:
        list: Lista de tarefas (dict).
    """
    return st.session_state["tarefas"]


def marcar_concluida(idx, status):
    """
    Marca uma tarefa como concluída ou não.
    Args:
        idx (int): Índice da tarefa.
        status (bool): Status de conclusão.
    """
    st.session_state["tarefas"][idx]["concluida"] = status


# -------------------
# Fim do arquivo
# -------------------
