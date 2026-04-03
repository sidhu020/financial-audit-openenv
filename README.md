---
title: Financial Audit OpenEnv
emoji: 💰
colorFrom: blue
colorTo: green
sdk: docker
pinned: false
---
# Financial Audit OpenEnv

## Overview
Simulates real-world financial auditing tasks:
- Fraud detection
- Spreadsheet correction
- Approval decisions

## Tasks
- Easy: Single fraud
- Medium: Formula correction
- Hard: Multi-step fraud + dependencies

## Actions
- flag_expense
- fix_formula
- approve_report
- reject_report
- request_info

## Setup
```bash
docker build -t audit .
docker run -p 7860:7860 audit