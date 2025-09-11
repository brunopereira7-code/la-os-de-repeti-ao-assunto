import streamlit as st
import time

st.title("Contagem regressiva")
st.header("laço de repetiçao")

numero=st.number_input("digite seu numero:",step=1,min_value=0)


if st.button("iniciar"):
    for i in range (numero,0,-1):
        st.write(i)
        time.sleep(1) 

    st.balloons()
    st.snow() 

else:
    st.info("informew o numero")



