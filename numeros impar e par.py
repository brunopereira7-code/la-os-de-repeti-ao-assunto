import streamlit as st 

st.title("numeros par e impar")

numero_1 =st.number_input("digite o numero",step=1,key="n1")
numero_2 =st.number_input("digite o numero",step=1,key="n2")
numero_3 =st.number_input("digite o numero",step=1,key="n3")
numero_4 =st.number_input("Digite o numero",step=1,key="n4")
numero_5 =st.number_input("digite o numero",step=1,key="n5")

st.write("clique no botao") 

if st.button("verificar"):
    numeros=[numero_1,numero_2,numero_3,numero_4,numero_5]

    for i, n in enumerate(numeros,start=1 ): 
        if n % 2 == 0:
            st.write(f"o numero {n} (posiçao{i}) é ** par** ")
    else:
        st.write(f"o numero {n}(posiçao {i} ) é **impar**") 


        