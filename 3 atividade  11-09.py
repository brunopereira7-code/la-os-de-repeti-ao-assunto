import streamlit as st 



st.title("Calculadora")
st.header("laço de repetiçao-for")
st.write("Escrever uma calculadora")

soma=0 
for i in range(1,6):
    numero=st.number_input(f"Digite o {i}º:",step=1,min_value=0)
    soma= soma+ numero
    # soma=n1+n2 tendo diferença

if st.button("iniciar"):
    st.success(f"A soma dos numeros é {soma}")
else:
    st.info("informe o numero")



