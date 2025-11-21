import streamlit as st

# Configurações da página
st.set_page_config(
    page_title="Verificador de Idade",
    page_icon="🛡️",
    layout="centered"
)

# Importa o CSS do Bootstrap e um CSS extra para deixar o visual mais moderno
st.markdown("""
    <link
        href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css"
        rel="stylesheet"
        integrity="sha384-ENjdO4Dr2bkBIFxQpeoTz1HIcje39Wm4jDKdf19U8gI4ddQ3GYNS7NTKfAdVQSZe"
        crossorigin="anonymous"
    >
    <style>
        body {
            background: #0f172a;
        }
        .main {
            background: radial-gradient(circle at top, #1f2933 0, #020617 60%);
            color: #e5e7eb;
        }
        .card-dashboard {
            background: #111827;
            border-radius: 18px;
            padding: 24px;
            box-shadow: 0 15px 35px rgba(0,0,0,0.5);
            border: 1px solid #1f2937;
        }
        .titulo-principal {
            font-size: 2.1rem;
            font-weight: 700;
            color: #f9fafb;
        }
        .subtitulo {
            font-size: 0.95rem;
            color: #9ca3af;
        }
        .rodape-texto {
            font-size: 0.75rem;
            color: #6b7280;
            text-align: center;
            margin-top: 20px;
        }
    </style>
""", unsafe_allow_html=True)

# Cabeçalho
st.markdown(
    """
    <div class="text-center mb-4">
        <h1 class="titulo-principal">🛡️ Verificador de Idade</h1>
        <p class="subtitulo">Uma interface moderna para identificar se o usuário é maior ou menor de idade.</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Layout principal em forma de "card"
with st.container():
    st.markdown('<div class="card-dashboard">', unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.write("### Dados do usuário")
        nome = st.text_input("Nome completo", placeholder="Digite seu nome aqui")
        idade = st.number_input("Idade", min_value=0, max_value=120, step=1)

        verificar = st.button("Verificar situação", type="primary")

        if verificar:
            if not nome:
                st.warning("Por favor, preencha o nome antes de continuar.")
            else:
                if idade < 18:
                    st.error(f"{nome}, você é **menor de idade**.")
                else:
                    st.success(f"{nome}, você é **maior de idade**.")

    with col2:
        st.write("### Resumo")
        st.metric("Idade informada", f"{int(idade)} anos")
        if idade < 18:
            st.caption("⚠ Situação: menor de idade.")
        elif idade >= 18:
            st.caption("✅ Situação: maior de idade.")
        else:
            st.caption("Preencha os dados para ver o resultado.")

    st.markdown("</div>", unsafe_allow_html=True)

# Rodapé
st.markdown(
    """
    <div class="rodape-texto">
        Desenvolvido por Walber em Python + Streamlit + Bootstrap.<br>
        Ideal para treinar lógica e interfaces modernas.
    </div>
    """,
    unsafe_allow_html=True
)
