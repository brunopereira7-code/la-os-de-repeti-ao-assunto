import streamlit as st
import time


st.title("Numero inteiro")

numero_1=st.number_input("digite seu numero 1",step=1,min_value=0)
numero_2=st.number_input("digite seu numero 2",step=1,min_value=0)
numero_3=st.number_input("digite seu numero 3",step=1,min_value=0)
numero_4=st.number_input("digite seu numero 4",step=1,min_value=0)
numero_5=st.number_input("digite seu numero 5",step=1,min_value=0)

if st.button("iniciar"):
    for i in range(1,6):
        resultado=numero_1 + i 
        resultado=numero_2 + i 
        resultado=numero_3 + i 
        resultado=numero_4 + i 
        resultado=numero_5 + i 

        st.info(f"{numero_1} + {i}={int(resultado)}")
        st.info(f"{numero_2} + {i}={int(resultado)}")
        st.info(f"{numero_3} + {i}={int(resultado)}")
        st.info(f"{numero_4} + {i}={int(resultado)}")
        st.info(f"{numero_5} + {i}={int(resultado)}")
        time.sleep(1)
    st.header("fim")
    