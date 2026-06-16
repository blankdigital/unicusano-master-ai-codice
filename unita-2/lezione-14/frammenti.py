# NOTA: questi sono FRAMMENTI DIDATTICI estratti dalla dispensa.
# Servono come riferimento alla lettura, NON ESEGUIRE direttamente questo file:
# alcuni frammenti dipendono da contesto definito nella dispensa (variabili,
# client, funzioni) e fallirebbero in isolamento. Per il codice eseguibile
# completo vedi gli esempio_NN.py della stessa lezione.

"""Frammenti didattici dalla dispensa - Lezione 14 U2: ROI & *Optimization*"""

# === Frammento 1 ===
def calculate_roi(
    manual_hours_per_month,
    hourly_cost,
    automation_dev_hours,
    automation_dev_cost_per_hour,
    monthly_maintenance_hours=2,
    monthly_api_costs=0
):
    # Risparmio mensile lordo
    monthly_savings = manual_hours_per_month * hourly_cost

    # Investimento iniziale
    dev_cost = automation_dev_hours * automation_dev_cost_per_hour

    # Costi mensili ricorrenti
    monthly_cost = (
        monthly_maintenance_hours * automation_dev_cost_per_hour
    ) + monthly_api_costs

    # Risparmio netto mensile
    net_monthly = monthly_savings - monthly_cost

    # Payback period (mesi per ripagare l'investimento)
    payback = dev_cost / net_monthly if net_monthly > 0 else float("inf")

    # ROI annuale
    annual_roi = (
        ((net_monthly * 12 - dev_cost) / dev_cost) * 100
        if dev_cost > 0 else 0
    )

    return {
        "monthly_savings_gross": f"{monthly_savings:.0f} EUR",
        "initial_investment": f"{dev_cost:.0f} EUR",
        "monthly_recurring_costs": f"{monthly_cost:.0f} EUR",
        "net_monthly_savings": f"{net_monthly:.0f} EUR",
        "payback_months": round(payback, 1),
        "annual_roi_percent": round(annual_roi, 1),
    }

