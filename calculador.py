import streamlit as st
import time

st.title("calculadora")
st.write("Escreva o numero")

numero=st.number_input("Digite seu numero:",step=1) 

if st.button("iniciar"):
    for i in range(1,11):
        resultado=numero*i
        st.info(f"{numero} x {i}={int(resultado)}")
        time.sleep(1)
    st.header("fim") 


#nao precisa adicionar variaveis 
