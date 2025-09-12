import streamlit as st 

st.title("atividade") 

pares=0
impares=0

for i in range(1,6):
    numero=st.number_input(f"digite o {i} o numero",step=1)
    if numero % 2 == 0:
        pares=pares+1
    else:
        impares=impares + 1 

if st.button("verificar"):
    st.info(f"quantidade de pares:{pares}")
    st.info(f"quantidades de impares {impares}")
    