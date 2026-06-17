<img width="1920" height="958" alt="Screenshot 2026-06-17 at 3 35 54 PM" src="https://github.com/user-attachments/assets/53a95eb0-7e50-413e-bba4-335ea8ee9800" />
<img width="1920" height="952" alt="Screenshot 2026-06-17 at 3 36 17 PM" src="https://github.com/user-attachments/assets/3413887f-a2b1-42e2-ac0e-65f4f22478bb" />
<img width="1920" height="955" alt="Screenshot 2026-06-17 at 3 36 32 PM" src="https://github.com/user-attachments/assets/ef211918-e76f-48d6-82e3-5d6ae4032137" />
# Mock SPV Portfolio Tracker

A self-directed learning project simulating Special Purpose Vehicle (SPV) administration in the Irish capital markets context. Built to develop hands-on understanding of the day-to-day work of a Transaction Analyst at a corporate services provider, ahead of applying for roles in this space.

## What this is

A multi-sheet Excel workbook tracking 10 mock Irish SPVs across the core areas a Transaction Analyst manages day-to-day, with a Streamlit dashboard for portfolio-level risk monitoring.

**Excel workbook** (`SPV_Portfolio_Tracker.xlsx`):
- **Portfolio Overview** — entity names, jurisdictions, deal types, underlying assets, originators, trustee structures
- **Statutory Obligations** — Annual Return Dates, B1 filing deadlines, financial statements, CRBOT filings, with live formulas computing days to deadline and status flags
- **AML / KYC Tracker** — risk ratings, refresh cycles (annual or semi-annual based on risk), World-Check screening, PEP/sanctions status, beneficial owner register state
- **Transaction Calendar** — coupon payments, loan rollovers, interest determination dates, note maturities, quarterly reports
- **Risk Dashboard** — KPI cards, portfolio composition pie chart, risk distribution bar chart, all driven by live formulas across the other sheets

**Streamlit dashboard** (`spv_dashboard.py`):
- Reads the Excel data and surfaces it as an interactive portfolio view
- KPI metrics for filings due, KYC refreshes, upcoming events, overdue obligations
- Charts for deal type composition and risk rating distribution
- Per-SPV drill-down with statutory, AML, and transaction detail

## How to run

```bash
pip install pandas openpyxl streamlit plotly
streamlit run spv_dashboard.py
```

## What I learned building this

- The structure of SPV administration: each entity has its own jurisdiction, deal type, calendar, and obligations, but a Transaction Analyst manages a portfolio of 8-15 simultaneously
- The Irish regulatory framework: Companies Registration Office (CRO) filings, the Central Register of Beneficial Ownership of Companies (CRBOT), Central Bank of Ireland AML guidelines
- The distinction between deal types: RMBS, CMBS, CLO, ABS, securitisation, loan agency, trustee mandates, and the underlying assets each refers to
- The role of intermediaries in a securitisation structure: trustees, security trustees, paying agents, calculation agents, listing agents
- The cadence of AML/KYC refresh based on risk rating, and the World-Check / PEP / sanctions screening process

## What's mock

All entities, names, dates, counterparties, addresses, and structures in this tracker are simulated. No real client data is used. The underlying structures (deal types, calendar patterns, obligation cycles) are drawn from publicly available descriptions of Irish SPV models.

## Tech

- Excel (advanced formulas, conditional formatting, embedded charts)
- Python, Pandas, openpyxl
- Streamlit, Plotly

## Why I built this

I am applying for capital markets Transaction Analyst roles in Dublin and wanted to develop a working understanding of the role's structure beyond reading job descriptions. Building this tracker gave me the vocabulary, calendar discipline, and obligation-tracking mindset needed to come into a real client portfolio ready to learn quickly.

---

Built by Vedant Limaye | [LinkedIn](https://linkedin.com/in/vedant-limaye-9b55b6226) | [GitHub](https://github.com/Vedantl39)
