# Billing-Aware Inventory Alert System

## Overview

The Billing-Aware Inventory Alert System is a Python-based automation solution designed to monitor
antiscalant stock levels for RO plants and generate proactive alerts based on billing cycles and
remaining inventory.

The system operates directly on structured Excel data without requiring any modifications to the
source file and is suitable for daily unattended execution using a task scheduler.

---

## Key Capabilities

- Excel-driven data ingestion (no manual Excel changes required)
- Column normalization and validation for inconsistent data sources
- Billing date–aware alert logic
- Inventory risk detection based on consumption and billing timelines
- Desktop notification alerts
- Automated email notifications via SMTP
- Designed for scheduled execution (e.g., Windows Task Scheduler)

---

## Business Logic Summary

An alert is triggered when **either** of the following conditions is met:

1. Remaining stock days are insufficient to reach the next billing date
2. The billing date is within a defined threshold window

This approach ensures operational continuity and prevents last-minute inventory shortages.

---

## Technology Stack

- Python 3.x
- Pandas
- Tkinter (desktop notifications)
- SMTP (email notifications)
- Excel (input data source)

---

## Project Structure

