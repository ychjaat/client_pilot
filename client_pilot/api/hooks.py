import frappe
from client_pilot.api.master_api import MasterRequest, get_tenant

def create_custom_fields():   
    document_type = "Google Settings" 

    # get last field of the DocType
    meta = frappe.get_meta(document_type)
    last_fieldname = meta.fields[-1].fieldname if meta.fields else None

    fields_to_create = [
        {
            "fieldname": "tab_break_gs",
            "label": "Google Sheet",
            "fieldtype": "Tab Break",
            "depends_on": "eval:doc.enable"  # 👈 will show only if enable is checked
        },
        {
            "fieldname": "google_sheet_id",
            "label": "Google Sheet ID",
            "fieldtype": "Data",           
        },
        {
            "fieldname": "google_sheet_sync",
            "label": "Google Sheet Sync",
            "fieldtype": "Table",
            "options": "GS Sync Table",
        },
    ]

    for field in fields_to_create:
        if not frappe.db.exists("Custom Field", {"dt": document_type, "fieldname": field["fieldname"]}):
            field.update({
                "doctype": "Custom Field",
                "dt": document_type,
                "insert_after": last_fieldname or ""  # "" = append if no fields
            })
            custom_field = frappe.get_doc(field)
            custom_field.insert()
            last_fieldname = field["fieldname"]  # update for next field


def remove_custom_fields():
    document_type = "Google Settings" 
    custom_field_names = ["tab_break_gs", "google_sheet_sync"]
    for fieldname in custom_field_names:
        custom_field_id = f"{document_type}-{fieldname}"
        if frappe.db.exists("Custom Field", custom_field_id):
            frappe.db.delete("Custom Field", custom_field_id)
            
            
            
def validate_quota(doc, handler=None):
    CORE_DOCTYPES = {
        "Activity Log",
        "Error Log",
        "DocType",
        "File",
        "Communication",
        "Version",
        "Scheduled Job Log",
        "Event Sync Log",
        "Dynamic Link",
        "Notification Log",
        "ToDo",
        "Email Queue",
        "Comment",
    }
    if doc.doctype in CORE_DOCTYPES:
        return  # skip system logs & metadata
    
    tenant_id = frappe.local.site 
    cache = frappe.cache()

    tenant = cache.get_value(f"tenant:{tenant_id}")
    if not tenant:       
        res = get_tenant(tenant_id=tenant_id)  # call master API
        if res and res.get('message'):
            tenant = res.get('message')
            cache.set_value(f"tenant:{tenant_id}", tenant, expires_in_sec=300)  # cache for 5 min

    if not tenant:
        frappe.throw("Your tenant is disabled.")

    if tenant.get("status") != "Active":
        frappe.throw("Your tenant is disabled.")
        
    



