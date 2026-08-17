"""
Predicts when a client should be contacted for their next visit.

Approach (intentionally simple):
1. Start from an industry-average interval per service type.
2. If the client has 2+ past visits of that service, use their own
   average gap instead - people deviate from the average a lot.
3. Return a suggested contact date, a few days before they'd actually
   be "due", so the message lands before they've made another plan.
"""

from datetime import datetime, timedelta

# Default days-until-return, per service type.
# These are placeholder industry-typical numbers - in production this
# would be learned from Sojo's real booking data instead of hardcoded.
SERVICE_INTERVALS_DAYS = {
    "haircut": 35,
    "color": 49,
    "facial": 28,
    "massage": 30,
    "nails": 21,
}

CONTACT_BUFFER_DAYS = 5  # reach out a few days before they're "due"


def _parse(date_str: str) -> datetime:
    return datetime.strptime(date_str, "%Y-%m-%d")


def predict_next_contact(client: dict) -> dict:
    visits = client["visits"]
    last_visit = visits[-1]
    service = last_visit["service"]
    last_date = _parse(last_visit["date"])

    # Look at the client's own history for this service type
    same_service_dates = [_parse(v["date"]) for v in visits if v["service"] == service]

    if len(same_service_dates) >= 2:
        gaps = [
            (same_service_dates[i] - same_service_dates[i - 1]).days
            for i in range(1, len(same_service_dates))
        ]
        interval = round(sum(gaps) / len(gaps))
        source = "client's own visit history"
    else:
        interval = SERVICE_INTERVALS_DAYS.get(service, 30)
        source = "service-type average (not enough personal history yet)"

    due_date = last_date + timedelta(days=interval)
    contact_date = due_date - timedelta(days=CONTACT_BUFFER_DAYS)

    return {
        "service": service,
        "last_visit_date": last_visit["date"],
        "predicted_due_date": due_date.strftime("%Y-%m-%d"),
        "suggested_contact_date": contact_date.strftime("%Y-%m-%d"),
        "interval_days": interval,
        "basis": source,
    }
