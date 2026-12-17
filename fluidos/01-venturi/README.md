# Venturi con control de caudal virtual
Reduce el diámetro de 80 mm a 40 mm. A caudal fijo la velocidad ideal pasa de 1 a 4 m/s. Para agua, a la misma altura y sin pérdidas, la diferencia de presión es aproximadamente 7,5 kPa.

## Ejecuta el laboratorio
Requiere Python 3 y no instala dependencias.

```sh
python3 venturi.py --meta 8 --salida resultados
python3 -m unittest -v
```

Abre `resultados/venturi.svg` en el navegador. A los 30 s cae la capacidad de una fuente **simulada**. Con la meta de 8 L/s, la válvula fija cae a 4,82 L/s hacia el final de la corrida y el controlador proporcional recupera hasta 7,12 L/s. No llega exactamente a la meta: ese es el error residual. Prueba otra meta y encuentra la diferencia en el CSV.

El Venturi calcula presión ideal; la válvula y la fuente usan un modelo sencillo de primer orden con parámetros sintéticos. No es un diseño calibrado ni se conecta a sensores, PLC, válvulas ni actuadores reales.
