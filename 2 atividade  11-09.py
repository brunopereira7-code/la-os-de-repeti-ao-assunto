# escrever um algoritmo que mostre os numeros impares
# entre 1 e 20

import streamlit as st
import time 

st.title("Numeros")
st.write("Escrever um algoritmo que mostra os numeros impares entao")
st.number_input("digite o numero")
st.write("clique no botao ")  

st.markdown("""
            """)


if st.button("iniciar"):
    for i in range(100,121,2):
        st.info(i)
        time.sleep(1)
    st.header("fim")


