import pandas as pd
import tkinter as tk
from tkinter import messagebox
import os
import re
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# =========================
# FILE SETTINGS
# =========================
# EXCEL_FILE =  YOUR FILE LOCATION
# SHEET_NAME =  YOUR SHEET NAME

# =========================
# EMAIL SETTINGS (EDIT THESE)
# =========================
EMAIL_SENDER = "yourmail@gmail.com"
EMAIL_PASSWORD = "YOUR_16_DIGIT_APP_PASSWORD"
EMAIL_RECEIVERS = [
    "operations@company.com",
    "service@company.com"
]

# =========================
# FILE CHECK
# =========================
# if not os.path.exists(EXCEL_FILE):
   # raise FileNotFoundError#(f"Excel file not found:\n{EXCEL_FILE}")

# =========================
# READ EXCEL
# =========================
df = pd.read_excel(
    #EXCEL_FILE,
    #sheet_name=SHEET_NAME,
    header=2
)

# =========================
# CLEAN COLUMN NAMES
# =========================
def clean(col):
    col = str(col).lower()
    col = re.sub(r'\s+', ' ', col)
    return col.strip()

df.columns = [clean(c) for c in df.columns]

# =========================
# REMOVE DUPLICATE COLUMNS
# =========================
df = df.loc[:, ~df.columns.duplicated()]

# =========================
# STANDARDIZE COLUMN NAMES
# =========================
column_map = {
    "customer name": "customer name",
    "location": "location",
    "current stock": "current stock",
    "saftey days": "safety days",
    "safety days": "safety days",
    "days remaining": "days remaining",
    "billing date": "billing date",
    "alert status": "alert status",
    "action required": "action required"
}

df = df.rename(columns=column_map)

# =========================
# REQUIRED COLUMNS CHECK
# =========================
required_cols = [
    "customer name",
    "location",
    "days remaining",
    "billing date",
    "alert status",
    "action required"
]

missing = [c for c in required_cols if c not in df.columns]
if missing:
    raise ValueError(f"Missing required column(s): {missing}")

# =========================
# BILLING DATE LOGIC
# =========================
today = datetime.today()
df["billing date"] = pd.to_datetime(df["billing date"], errors="coerce")
df["days to billing"] = (df["billing date"] - today).dt.days

# =========================
# SMART ALERT CONDITION
# =========================
alert_df = df[
    (df["days remaining"] < df["days to billing"]) |
    (df["days to billing"] <= 5)
]

# =========================
# EMAIL FUNCTION
# =========================
def send_email_alert(subject, body):
    msg = MIMEMultipart()
    msg["From"] = EMAIL_SENDER
    msg["To"] = ", ".join(EMAIL_RECEIVERS)
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()
        print("Email alert sent successfully.")
    except Exception as e:
        print("Email sending failed:", e)

# =========================
# POP-UP + EMAIL ALERT
# =========================
if not alert_df.empty:
    message = "ANTISCALANT STOCK ALERT (BILLING-AWARE)\n\n"

    for _, row in alert_df.iterrows():
        message += (
            f"Customer : {row['customer name']}\n"
            f"Plant    : {row['location']}\n"
            f"Days Left: {row['days remaining']}\n"
            f"Billing In: {row['days to billing']} days\n"
            f"Action   : {row['action required']}\n"
            "-----------------------------\n"
        )

    # POP-UP
    root = tk.Tk()
    root.withdraw()
    messagebox.showwarning("Antiscalant Alert", message)

    # EMAIL
    send_email_alert(
        subject="🚨 Antiscalant Stock Alert – Billing Aware",
        body=message
    )

else:
    print("No billing-related antiscalant alerts. All plants OK.")
