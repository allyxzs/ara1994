# ara1994 · Sous Vide Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Notas de tiempo y temperatura del baño maría — con los márgenes de seguridad escritos en tinta.**

## Qué hace

Estima cuánto tarda una pieza de cierto grosor en alcanzar la temperatura del baño en su centro, suma una estimación de pasteurización por rango de temperatura y marca baños demasiado fríos para ser seguros.

## Demo (determinista, sin conexión)

```bash
./bin/ara1994 demo
./bin/ara1994 bath exemplo/bath.json
```

```json
{
  "protein": "beef",
  "thickness_mm": 40.0,
  "bath_c": 56.5,
  "bath_f": 133.7,
  "frozen": false,
  "heat_to_core_min": 144,
  "pasteurize_hold_min": 180,
  "total_min": 324,
  "usual_range_c": "54.4-65",
  "safety": [
    "verify bath temperature with a calibrated thermometer",
    "bags fully submerged, no air pockets",
    "chill leftovers fast in an ice bath, then refrigerate",
    "official pasteurization tables override this notebook"
  ],
  "warnings": [
    "Total time over 4 hours: plan carefully, keep the bath covered (evaporation), and chill leftovers fast in an ice bath."
  ]
}
```

![Captura de la interfaz](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1994 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1994 serve        # http://127.0.0.1:19940
./bin/ara1994 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1994","porta":19940}` |
| `GET /api/demo` | resultado de la demo determinista |
| `POST /api/bath` | cálculo principal, cuerpo JSON como `exemplo/bath.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos del núcleo, la validación, el determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres README.

## Privacidad

Local y privado: escucha solo en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Este cuaderno no sustituye las tablas oficiales de pasteurización ni la orientación de seguridad alimentaria. Por debajo de 54,4 °C las bacterias pueden multiplicarse: nunca mantengas comida en ese rango; entre 54,4 y 60 °C la pasteurización es lenta y el grosor y la temperatura inicial importan enormemente. Las aves y la carne molida requieren temperaturas mayores o tiempos largos verificados; las personas inmunocomprometidas deben evitar la cocción a baja temperatura. Enfría las sobras rápido en baño de hielo, refrigera y recalienta con seguridad. Ante la duda, usa una tabla publicada (p. ej. Baldwin) y un termómetro calibrado.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (19xx — Comida, Sabor y Orígenes).
