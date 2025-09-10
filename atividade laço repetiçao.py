# verificando a media
# solicite ao usuario a media do aluno
# se maior ou igual a 7,mostre como aprovado
# caso contrario,mostre como reprovado

import streamlit as st

st.title("Notas de aula")

nota=st.number_input("Digite sua nota:",min_value=0,max_value=100,step=1)


if st.button("Calcular"):
    if nota >=7:
        st.success("aprovado")
    elif nota <7: 
        st.error("reprovado")
        
else:
    st.info("digite a nota")



