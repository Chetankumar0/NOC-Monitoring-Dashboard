# NOC Monitoring Dashboard
![Dashboard Overview](dashboard.png)
![Server CPU Chart](chart.png)

A Network Operations Center (NOC) dashboard built with Python, Pandas and Streamlit.

## Features
- Total, online and offline device count
- Automatic alerts for devices that are down
- High CPU warning for servers
- Device table and server CPU chart

## Note
All data is simulated (1000 devices generated with Python). Real monitoring (Ping/SNMP) can be added later.

## How to run
pip install -r requirements.txt
python -m streamlit run app.py
