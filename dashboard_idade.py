import streamlit as st

# Configurações da página
st.set_page_config(
    page_title="Verificador de Idade",
    page_icon="🛡️",
    layout="centered"
)

def setup_styles():
    """Isola a estilização CSS para manter o código limpo."""
    st.markdown("""
        <link
            href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css"
            rel="stylesheet"
        >
        <style>
            body { background: #0f172a; }
            .card-dashboard {
                background: #111827;
                border-radius: 18px;
                padding: 24px;
                box-shadow: 0 15px 35px rgba(0,0,0,0.5);
                border: 1px solid #1f2937;
                color: #e5e7eb;
            }
            .titulo-principal { font-size: 2.1rem; font-weight: 700; color: #f9fafb; text-align: center; }
            .subtitulo { font-size: 0.95rem; color: #9ca3af; text-align: center; margin-bottom: 2rem; }
            .rodape-texto { font-size: 0.75rem; color: #6b7280; text-align: center; margin-top: 20px; }
        </style>
    """, unsafe_allow_html=True)

def main():
    setup_styles()

    # Cabeçalho
    st.markdown('<h1 class="titulo-principal">🛡️ Verificador de Idade</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitulo">Interface técnica para validação de maioridade.</p>', unsafe_allow_html=True)

    # Conteúdo Principal
    with st.container():
        st.markdown('<div class="card-dashboard">', unsafe_allow_html=True)
        
        col1, col2 = st.columns([2, 1])

        with col1:
            st.write("### Dados do usuário")
            nome = st.text_input("Nome completo", placeholder="Digite seu nome aqui").strip().title()
            idade = st.number_input("Idade", min_value=0, max_value=120, step=1)
            verificar = st.button("Verificar situação", type="primary")

        # Lógica de status
        eh_maior = idade >= 18
        status_texto = "Maior de idade" if eh_maior else "Menor de idade"
        status_icon = "✅" if eh_maior else "⚠️"

        with col2:
            st.write("### Resumo")
            st.metric("Idade informada", f"{int(idade)} anos")
            st.caption(f"{status_icon} Situação: {status_texto}")

        # Feedback de validação (Ajustado para não exibir códigos técnicos)
        if verificar:
            if not nome:
                st.warning("Por favor, preencha o nome antes de continuar.")
            else:
                mensagem = f"{nome}, você é **{status_texto.lower()}**."
                if eh_maior:
                    st.success(mensagem)
                else:
                    st.error(mensagem)

        st.markdown("</div>", unsafe_allow_html=True)

    # Rodapé
    st.markdown(
        """
        <div class="rodape-texto">
            Desenvolvido em Python + Streamlit + Bootstrap.<br>
            Foco em lógica de programação e Clean Code.
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
