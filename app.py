import streamlit as st
import pandas as pd
import plotly.express as px

st.header("My First app ")
st.write("Hello World")
st.divider()


# Load data
@st.cache_data # use this to load ur data faster
def load_data():
    return pd.read_csv("data/sales_data.csv")

df= load_data()

st.header("1. Inspect the data")
st.write("*st.data_editor* allows to display and edit data ")
st.data_editor(df)


st.header("2. Get Started with a Simple Bar Chart")
st.write("Let's Start")
fig = px.bar(
    df,
    x='Product_Category',
    y='Quantity_Sold',
    color='Customer_Type',
    title='Quantity Sold by Product Category'
)
st.plotly_chart(fig)

st.header("3. Lets make it interactive")
st.write("Its your turn to select Product Category")

# using st.selectbox

selected_product = st.selectbox("Select a Product",
                                list(df.Product_Category.unique())[::-1])

if selected_product:
    df_selected_product = df[df.Product_Category==selected_product]

    ## Display Chart
    fig = px.bar(
        df_selected_product,
        x='Product_Category',
        y='Quantity_Sold',
        color='Customer_Type',
        title='Quantity Sold by Product Category'
)
    st.plotly_chart(fig)
    