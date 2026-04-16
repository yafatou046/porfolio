import streamlit as st
st.title("welcome to our app")
st.header("titre d'une section")
st.subheader("titre d'une sous section")
st.write("mbour kankourang")
st.markdown("""voici les etapes pour creer
*etape1
*etape2""")
st.button("envoyer")
st.radio("votre genre",["homme","femme"])
st.selectbox("your choise",["","phyton","sig","teledetecton","carto"])
st.multiselect("your choise",["","geomatigue","gl","mecanique","informatique"])

#alerte
st.info("informatique")
st.success("bac 2025")
st.warning("attention")
st.error("error")

#saisir
st.text_input("nom")
st.number_input("age")
st.date_input("date")
st.time_input("heure")
st.text_area("commentaire")

#media
st.image("photo.jpg")
st.balloons("balloons")


with st.sidebar:
    st.header("barre")
    #alerte
    st.info("informatique")
    st.success("waouh")
    st.warning("attention")
    st.error("error")

    
st.write("-----")
st.header("application calcule somme")

a = st.number_input("nombre 1")
b = st. number_input("nombre 2")
if st.button("resultat"):
    somme = a+b
    st.info(somme)