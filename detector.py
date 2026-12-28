import pandas as pd
from sklearn.ensemble import IsolationForest

COLUMNAS = ["fecha", "cajero", "monto", "descuento", "anulada"]


def analizar(ventas):
    """Devuelve las ventas con una columna 'motivos' que explica cada alerta."""
    faltan = [c for c in COLUMNAS if c not in ventas.columns]
    if faltan:
        raise ValueError("Faltan columnas: " + ", ".join(faltan))
    df = ventas.copy()
    df["fecha"] = pd.to_datetime(df["fecha"])
    motivos = [[] for _ in range(len(df))]

    def marcar(condicion, texto):
        for i, cumple in enumerate(condicion):
            if cumple:
                motivos[i].append(texto)

    # Reglas simples
    marcar(df["descuento"] > 30, "Descuento mayor a 30 %")
    marcar((df["fecha"].dt.hour < 7) | (df["fecha"].dt.hour >= 22), "Fuera de horario")
    anuladas = df.groupby([df["cajero"], df["fecha"].dt.date])["anulada"].transform("sum")
    marcar((df["anulada"] == 1) & (anuladas >= 3), "3 o más anulaciones del cajero en el día")

    # Modelo: ventas que se salen de lo normal
    if len(df) >= 50:
        datos = df[["monto", "descuento"]].assign(hora=df["fecha"].dt.hour)
        modelo = IsolationForest(contamination=0.03, random_state=42)
        marcar(modelo.fit_predict(datos) == -1, "Patrón poco común")

    df["motivos"] = [", ".join(m) for m in motivos]
    return df
