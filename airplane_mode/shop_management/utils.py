import frappe

def send_rent_reminders():
    settings = frappe.get_single("Shop Settings")
    if not settings.enable_rent_reminders:
        return

    tenants = frappe.get_all("Tenant", fields=["name", "email"])
    for tenant in tenants:
        if tenant.email:
            frappe.sendmail(
                recipients=[tenant.email],
                subject="Rent Payment Reminder",
                message=f"Hi {tenant.name},\n\nThis is a reminder to pay your monthly rent.\n\nRegards,\nAirport Authority"
            )
