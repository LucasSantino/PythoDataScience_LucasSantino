#Importação das bibliotecas:
import streamlit as st
import pandas as pd
import plotly.express as px

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


#Criação do dashboard
st.title('Minha primeira aplicação em Stramilit')
st.write("Olá mundo!")