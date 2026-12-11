import streamlit as st
import pandas as pd
import joblib
import sklearn
print(sklearn.__version__)
st.set_page_config(
    page_title="wine Quality",
    page_icon="🍷"
)
@st.cache_resource
def load_model():
    return joblib.load("wine_quality_model.pkl")

model=load_model()

st.title("Wine quality check")

st.text("user inputs")

with st.form("inputs"):
    col1,col2=st.columns(2)
    with col1:
        fixed=st.number_input("fixed acidity",max_value=16,min_value=3)
        volatile=st.number_input("volactile",max_value=2,min_value=0)
        chlorides=st.slider("chlorides",max_value=2,step=0.01)
        freesulfur=st.number_input("ree sulfur",max_value=100)
        ph=st.slider("Ph value",max_value=5,step=0.01)
        sulphates=st.slider("sulphates",max_value=3,step=0.01)
    with col2:   
        citric=st.number_input("ciric acid",min_value=0,max_value=2)
        residual=st.number_input("residual sugur",max_value=20,min_value=0)
        sulfurdioxide=st.number_input("total sulfur dioxide",max_value=300)
        density=st.slider("density",max_value=2,step=0.01)
        alcohol=st.number_input("alcohol",max_value=15)

    submit=st.form_submit_button("from submitted")


if submit:
    data=pd.DataFrame([{
        'fixed acidity':fixed,
        'volatile acidity':volatile,
        'citric acid':citric,
        'residual sugar':residual,
        'chlorides':chlorides,
        'free sulfur dioxide':freesulfur,
        'total sulfur dioxide':sulfurdioxide,
        'density':density,
        'pH':ph,
        'sulphates':sulphates,
        'alcohol':alcohol
    }])
    prediction=model.predict(data)

    if prediction==1:
        st.success("good quality")
    else:
        st.warning("bad quality")









