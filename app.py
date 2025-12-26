import streamlit as st 
import pandas as pd
from sklearn.linear_model import LinearRegression


df = pd.read_csv('pizza.csv')
model = LinearRegression()
x = df[['diametro']]
y = df[['preco']]
model.fit(x, y)

st.title('Previsor de Preço de Pizza')
st.divider()

diametro=st.number_input('Diametro da Pizza (cm)', min_value=0, max_value=100, step=1, key='diametro')
if diametro:
    preco_previsto = model.predict([[diametro]])[0][0]
    st.write(f"o valor da pizza com diametro de {diametro} é de R$ {preco_previsto:.2f}.")
    