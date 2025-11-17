import requests, os
CRM_URL = os.getenv("CRM_WEBHOOK", "http://localhost:9000/webhook/lead")
CRM_API_KEY = os.getenv("CRM_API_KEY", "")

def push_to_crm(lead_payload):
    headers = {"Content-Type":"application/json"}
    if CRM_API_KEY:
        headers["Authorization"] = f"Bearer {CRM_API_KEY}"
    try:
        r = requests.post(CRM_URL, json=lead_payload, headers=headers, timeout=5)
        r.raise_for_status()
        return True
    except Exception as e:
        print("CRM push failed:", e)
        return False
