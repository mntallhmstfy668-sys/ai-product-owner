# Run from the folder that contains app.py:   .\run_dashboard.ps1
$py = "C:\Users\Menna Tullah Samir\AppData\Local\Python\pythoncore-3.15-64\python.exe"

& $py -m pip install flask requests

# n8n address (production webhook URL)
$env:N8N_WEBHOOK_BASE = 'https://dev-automation-space.app.n8n.cloud/webhook' 

# Same user/password as the n8n credential "PO Reviewer Basic Auth"
$env:N8N_PM_USER = 'Menna_samir12'
$env:N8N_PM_PASS = 'stem@2020'

# Login for the Product Manager page of THIS dashboard (what the PM types at /pm/)
$env:DASH_PM_USER = 'manager'
$env:DASH_PM_PASS = 'Manager2026'
$env:PORT = '8000'
& $py app.py 