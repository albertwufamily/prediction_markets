# Prediction Markets Quant Research

A lightweight starter repo for quant research on prediction markets.

## Getting Started

```bash
uv pip install -e .
```

Then in your notebooks or scripts:

```python
from pmquant.data.loaders import load_market_data
```

## Recommended Project Structure

- `configs/` — YAML configs for data + backtests
- `data/` — raw / processed / interim market data
- `notebooks/` — research notebooks
- `src/pmquant/` — your Python package
- `tests/` — unit tests
