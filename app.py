import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="NOC Monitoring Dashboard", layout="wide")
st.title("NOC Monitoring Dashboard")

# ---------- Simulated data (1000 devices) ----------
random.seed(1)

rows = []

for i in range(1, 801):
    rows.append({"Device": f"PC-{i}", "Type": "Computer"})

for i in range(1, 101):
    rows.append({"Device": f"Switch-{i}", "Type": "Switch"})

for i in range(1, 51):
    rows.append({"Device": f"Router-{i}", "Type": "Router"})

for i in range(1, 51):
    rows.append({"Device": f"Server-{i}", "Type": "Server"})

for row in rows:
    if random.random() < 0.03:
        row["Status"] = "Offline"
        row["CPU"] = 0
    else:
        row["Status"] = "Online"
        row["CPU"] = random.randint(10, 70)

# Hamare 2 scenarios
rows[900]["Device"] = "Gurgaon-Router-01"
rows[900]["Status"] = "Offline"
rows[900]["CPU"] = 0

rows[950]["Status"] = "Online"
rows[950]["CPU"] = 96

df = pd.DataFrame(rows)

# ---------- Summary cards ----------
total = len(df)
online = (df["Status"] == "Online").sum()
offline = total - online

col1, col2, col3 = st.columns(3)
col1.metric("Total Devices", total)
col2.metric("Online", online)
col3.metric("Offline", offline)

# ---------- Alerts ----------
st.subheader("Active Alerts")
for i, row in df.iterrows():
    if row["Status"] == "Offline":
        st.error(f"{row['Device']} is DOWN")
    elif row["CPU"] > 90:
        st.warning(f"{row['Device']} CPU is {row['CPU']}%")

# ---------- Device table ----------
st.subheader("All Devices")
st.dataframe(df, use_container_width=True)

# ---------- CPU chart (sirf servers) ----------
st.subheader("Server CPU Usage")
servers = df[df["Type"] == "Server"]
st.bar_chart(servers.set_index("Device")["CPU"])