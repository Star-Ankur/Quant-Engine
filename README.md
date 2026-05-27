# Breeze Quant Research Scaffold

A modular Python scaffold for Indian market quant research with Breeze SDK integration, resilient historical retrieval, and partitioned parquet output.

## Project Structure

```text
quant-research/
  configs/
  data/
    logs/
    parquet/
    raw/breeze/
  notebooks/
  scripts/
  src/
    breeze/
    storage/
  .env
  .gitignore
  README.md
  requirements.txt
```

## Setup

1. Create a virtual environment and activate it.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Populate `.env`:

```env
BREEZE_API_KEY=...
BREEZE_SECRET_KEY=...
BREEZE_SESSION_ID=...
```

## Usage

Run connection test:

```bash
python scripts/test_connection.py
```

Fetch RELIANCE daily history for last 30 days:

```bash
python scripts/fetch_reliance.py --days 30
```

## Expected Outputs

- Logs: `data/logs/quant_research.log`
- Raw API snapshots: `data/raw/breeze/reliance_*.json`
- Partitioned parquet: `data/parquet/symbol=RELIANCE/year=YYYY/month=MM/data.parquet`

## Troubleshooting

- If auth fails, verify `BREEZE_API_KEY`, `BREEZE_SECRET_KEY`, and `BREEZE_SESSION_ID` values.
- If data fetch retries repeatedly, inspect logs for transport errors and API payload details.
- If Breeze import fails, ensure `breeze-connect` installed from `requirements.txt`.
