# ara1994 · Sous Vide Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Notas de tempo e temperatura do banho-maria — com as margens de segurança escritas a tinta.**

## O que faz

Estima quanto tempo uma peça de dada espessura leva para o centro atingir a temperatura do banho, soma uma estimativa de pasteurização por faixa de temperatura e sinaliza banhos frios demais para serem seguros.

## Demo (determinística, offline)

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

![Print da interface](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1994 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1994 serve        # http://127.0.0.1:19940
./bin/ara1994 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês por padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1994","porta":19940}` |
| `GET /api/demo` | resultado da demo determinística |
| `POST /api/bath` | cálculo principal, corpo JSON como `exemplo/bath.json` |

Todos os endpoints são JSON local; nada sai da sua máquina.

## Testes

```bash
make check
```

Os testes cobrem os cálculos do núcleo, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local e privado: escuta só em 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

Este caderno não substitui tabelas oficiais de pasteurização nem orientação de segurança alimentar. Abaixo de 54,4 °C bactérias podem se multiplicar — nunca mantenha alimento nessa faixa; entre 54,4 e 60 °C a pasteurização é lenta e espessura/temperatura inicial importam enormemente. Aves e carne moída exigem temperaturas maiores ou tempos longos verificados; pessoas imunocomprometidas devem evitar cozimento em baixa temperatura. Resfrie sobras rápido em banho de gelo, refrigere e reaqueça com segurança. Na dúvida, use uma tabela publicada (ex.: Baldwin) e termômetro calibrado.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (19xx — Comida, Sabor & Origens).
