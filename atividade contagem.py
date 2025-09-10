import streamlit as st

# Define o título da página
st.title("Calculadora de Notas")

# st.columns cria um layout lado a lado para organizar melhor os inputs
col1, col2 = st.columns(2)

# Usar o with col1 para colocar o primeiro input na primeira coluna
with col1:
    # O parâmetro 'key' é uma boa prática para diferenciar widgets do mesmo tipo
    n1 = st.number_input("Digite sua primeira nota", key="nota1")

# Usar o with col2 para colocar o segundo input na segunda coluna
with col2:
    n2 = st.number_input("Digite sua segunda nota", key="nota2")

# Este bloco de código só será executado quando o botão for pressionado
if st.button("Calcular Resultados"):
    # --- Seus Cálculos (com a média corrigida) ---
    soma = n1 + n2
    produto = n1 * n2
    media = (n1 + n2) / 2  # A média correta é a soma dividida por 2
    maior = max(n1, n2)
    menor = min(n1, n2)

    # --- Exibição dos Resultados na Tela ---
    st.header("Resultados") # st.header cria um subtítulo
    st.write(f"Soma das notas: {soma}")
    st.write(f"Produto das notas: {produto}")
    st.write(f"Média das notas: {media:.2f}") # Formata a média para 2 casas decimais
    st.write(f"Maior nota: {maior}")
    st.write(f"Menor nota: {menor}")

    # Adicionando uma lógica extra com feedback visual
    if media >= 7.0:
        st.success("🎉 Parabéns! Você foi aprovado(a)!")
    elif media >= 5.0:
        st.warning(" Atenção! Você está de recuperação.")
    else:
        st.error("😥 Infelizmente, você foi reprovado(a).")