import streamlit as st
import time

st.title("calculadora")
n1=st.number_input("digite o numero 1:")
n2=st.number_input("digite o numero 2:")

st.write("clique no botao")
#eu botei os calculo na variavel do botao era pra bota no if st.button
soma=n1+n2
subtraçao=n1-n2
multiplicacao=n1*n2
divisao=n1/n2


if st.button("iniciar"):
    st.write(f"a sua soma é{soma}")
    st.write(f"a sua subtraçao é{subtraçao}")
    st.write(f"a sua multiplicaçao é{multiplicacao}")
    st.write(f"a sua divisao é {divisao}")

