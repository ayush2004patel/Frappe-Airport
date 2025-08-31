import frappe

def execute(filters=None):
    columns = [
        {"label": "Airline", "fieldname": "airline", "fieldtype": "Link", "options": "Airline", "width": 200},
        {"label": "Revenue", "fieldname": "revenue", "fieldtype": "Currency", "width": 150}
    ]
    
    data = frappe.db.get_all(
        "Airplane Ticket",
        fields=["airline", "SUM(price) as revenue"],
        group_by="airline",
        as_list=False
    )
    
    total_revenue = sum([d['revenue'] or 0 for d in data])
    chart = {
        "data": {
            "labels": [d["airline"] for d in data],
            "datasets": [{"values": [d["revenue"] or 0 for d in data]}]
        },
        "type": "donut"
    }

    summary = [{"label": "Total Revenue", "value": total_revenue, "indicator": "green"}]

    return columns, data, None, chart, summary
