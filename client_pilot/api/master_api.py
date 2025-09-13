import requests
import frappe

class MasterRequest:
    def __init__(self):
        self.master_url = frappe.conf.get("master_api_url").rstrip("/")
        self.api_key = frappe.conf.get("master_api_key")
        self.api_secret = frappe.conf.get("master_api_secret")

        if not all([self.master_url, self.api_key, self.api_secret]):
            frappe.throw("Master API credentials are not configured in common_site_config.json")

        self.headers = {
            "Authorization": f"token {self.api_key}:{self.api_secret}",
            "Content-Type": "application/json"
        }

    def get(self, endpoint, params=None):
        url = f"{self.master_url}{endpoint}"
        res = requests.get(url, params=params, headers=self.headers, timeout=30)
        self._handle_error(res)
        return res.json()

    def post(self, endpoint, payload=None):
        url = f"{self.master_url}{endpoint}"
        res = requests.post(url, json=payload or {}, headers=self.headers, timeout=30)
        self._handle_error(res)
        return res.json()

    def _handle_error(self, res):
        try:
            res.raise_for_status()
        except requests.HTTPError as e:
            frappe.log_error(f"Master API Error: {res.text}", "Client Pilot")
            raise e
        
        
        
        
@frappe.whitelist(allow_guest=False)
def get_apps():
    req = MasterRequest()
    data = req.get("/api/method/site_pilot.api.app.get_app_list")
    return data

@frappe.whitelist(allow_guest=False)
def get_tenant(tenant_id: str):
        req = MasterRequest()
        return req.get(f"/api/method/site_pilot.api.tenant.get_tenant?tenant_id={tenant_id}")