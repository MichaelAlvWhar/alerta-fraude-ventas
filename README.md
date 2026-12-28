# Alerta de fraude en ventas

App que señala ventas sospechosas con reglas y un modelo Isolation Forest, y explica el motivo.

## Ejecutar
```
pip install -r requirements.txt
python -m streamlit run app.py
```

## Formato del CSV
`fecha, cajero, monto, descuento, anulada` (descuento en porcentaje, anulada 0 o 1).

## Limitaciones
Los datos de ejemplo son ficticios. Una alerta requiere revisión humana.
