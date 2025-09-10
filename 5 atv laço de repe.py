import streamlit as st 
import time

st.title("laço de repetiçao - for") 

st.header("contagem de 1 a 10.")

numero= st.number_input("digite seu numero",step=1)

if st.button("iniciar"):
    for i in range(0,numero+1,5):
        st.write(i)
        time.sleep(1)
    st.header("fim")