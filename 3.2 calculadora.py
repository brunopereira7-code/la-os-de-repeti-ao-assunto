import streamlit as st

st.title("calculadora")

n1=st.number_input("digite seu n1:",value=0.0,format="%.2f")
n2=st.number_input("digite seu n2:",value=0.0,format="%.2f")

st.write("clique no botao")
#criar o botao so vai calcular se o botao for apertado

if st.button("calcular"):
    soma=n1+n2
    subtracao=n1-n2
    multiplicacao=n1*n2
 
 #exibir os resultados
st.write(f"sua soma é:{soma}")
st.write(f"subtraçao{subtracao}")
st.write(f"multiplicaçao:{multiplicacao}")


# --- CORREÇÃO 2: Verificação de Divisão por Zero ---
    # Antes de dividir, verificamos se o segundo número (n2) é diferente de zero.
if n2 != 0:
    divisao = n1 / n2
    st.info(f"Divisão: {n1} / {n2} = {divisao}")
else:
 # Se n2 for igual a zero, exibe uma mensagem de erro em vez de tentar dividir.
    st.error("Erro: Não é possível dividir por zero.")
