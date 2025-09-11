# escrever um algoritmo que mostra os numeros entre 100 e 120

import streamlit as st
import time


st.title("atividade:1")

st.header("laço de repetiçao:for")

numero = st.number_input("digite seu numero:",step=10)

if st.button("iniciar"):
    for i in range(100,120,2):
        st.info(i)
        time.sleep(1)

    st.success("fim") 
    