# Mock SPV Portfolio Tracker

A self-directed learning project simulating Special Purpose Vehicle (SPV) administration in the Irish capital markets context. Built to develop hands-on understanding of the day-to-day work of a Transaction Analyst at a corporate services provider, ahead of applying for roles in this space.

## What this is

A multi-sheet Excel workbook tracking 10 mock Irish SPVs across:
- Statutory obligations (Annual Returns, B1 filings, financial statements)
- AML/KYC refresh cycles by risk rating
- Transaction calendar (coupon payments, rollovers, interest determination dates)
- A Streamlit dashboard reading the Excel data for risk monitoring

## What I learned

- The structure of SPV administration: each entity has its own jurisdiction, deal type, calendar, and obligations, but a Transaction Analyst manages a portfolio of 8-15 simultaneously
- The Irish regulatory framework: CRO filings, CRBOT beneficial ownership register, Central Bank of Ireland AML guidelines
- The distinction between deal types: RMBS, CMBS, CLO, ABS, securitisation, and the underlying assets each refers to
- The role of trustees, paying agents, calculation agents in a securitisation structure
- The cadence of AML/KYC refresh based on risk rating

## What's mock

All entities, names, counterparties, and dates are simulated. No real client data is used. Underlying structures are drawn from publicly available descriptions of Irish SPV models.

## Tech

Excel (advanced formulas, conditional formatting), Python, Pandas, Streamlit, Plotly.

## Why I built this

I am applying for capital markets Transaction Analyst roles in Dublin and wanted to develop a working understanding of the role's structure beyond reading job descriptions. Building this tracker gave me the vocabulary, calendar discipline, and obligation-tracking mindset needed to come into a real client portfolio ready to learn quickly.
