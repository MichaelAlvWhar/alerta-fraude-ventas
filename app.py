import pandas as pd
import streamlit as st

from detector import analizar

st.set_page_config(page_title="Alerta de fraude en ventas", page_icon="🔎", layout="wide")
st.title("🔎 Alerta de fraude en ventas")
st.caption("Una alerta significa “revisar”, no que alguien sea culpable.")

archivo = st.file_uploader("Sube tus ventas en CSV", type="csv")
try:
    df = analizar(pd.read_csv(archivo if archivo else "ventas_ejemplo.csv"))
except Exception as error:
    st.error(f"No se pudo leer el archivo. {error}")
    st.stop()

if not archivo:
    st.info("Estás viendo datos ficticios de ejemplo.")

alertas = df[df["motivos"] != ""]
a, b, c = st.columns(3)
a.metric("Ventas", len(df))
b.metric("Para revisar", len(alertas))
c.metric("Monto para revisar", f"S/ {alertas['monto'].sum():,.2f}")

st.subheader("Alertas por cajero")
st.bar_chart(alertas["cajero"].value_counts())
st.subheader("Ventas para revisar")
st.dataframe(alertas, hide_index=True)
st.download_button("Descargar alertas", alertas.to_csv(index=False), "alertas.csv")
