from datetime import datetime, timedelta, timezone


def billing_months(trips):
  if not trips:
    return {}

  result = {}
  for trip in trips:
    if trip.get("city") != "San Francisco":
      continue
    if trip.get("status") != "completed":
      continue
    ts = trip.get("completed_utc")
    if not ts:
      continue

    dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
    if dt.tzinfo is not None:
      dt = dt.astimezone(timezone.utc).replace(tzinfo=None)

    pacific = dt - timedelta(hours=8)
    result[trip["trip_id"]] = pacific.strftime("%Y-%m")

  return result  
