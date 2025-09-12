import streamlit as st 


st.title("Media de notas")

soma=0

for i in range(4):
    nota = st.number_input(f"digite a {i+1}ª nota:")
    soma= soma + nota 
    media=soma/4 

if st.button ("medir"):
    st.info(f"sua media é {media}")






    