import streamlit as st 

st.title("Passar de ano")

soma=0

for i in range(3):
    nota=st.number_input(f"digite sua nota {i+1} nota")
    soma=soma+nota
    media=soma/4

if st.button ("medir"):
    st.info(f"sua media é {media:.1f} ") 
    
    if media >=7:
        st.success("parabens") 
        st.balloons()

    elif media < 7:
        st.warning("recuperaçao")
        st.snow()
else:
    st.info("Digite a nota")

