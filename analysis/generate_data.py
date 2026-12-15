"""Generate a synthetic booking-enquiry dataset for the case study.
All data is fictional and created for portfolio purposes."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
n = 1800
dates = pd.to_datetime("2026-01-05") + pd.to_timedelta(rng.integers(0, 182, n), unit="D")
channel = rng.choice(["Phone", "Email", "Walk-in", "Web form"], n, p=[0.42, 0.28, 0.18, 0.12])
branch = rng.choice(["City", "Belconnen", "Woden", "Gungahlin", "Tuggeranong"], n, p=[0.3, 0.2, 0.18, 0.17, 0.15])
room = rng.choice(["Meeting room", "Study pod", "Community hall", "Computer lab"], n, p=[0.4, 0.3, 0.18, 0.12])
base = {"Phone": 2.6, "Email": 3.4, "Walk-in": 1.2, "Web form": 2.9}
handling = np.round([max(0.3, rng.normal(base[c], 0.8)) for c in channel], 1)  # business days to confirm
staff_min = np.round([max(3, rng.normal({"Phone": 11, "Email": 9, "Walk-in": 8, "Web form": 7}[c], 3)) for c in channel])
outcome = rng.choice(["Confirmed", "Double-booked", "No-show", "Cancelled"], n, p=[0.74, 0.07, 0.11, 0.08])
pd.DataFrame({"enquiry_id": [f"BK{10000+i}" for i in range(n)], "date": dates.date, "branch": branch,
              "channel": channel, "room_type": room, "days_to_confirm": handling,
              "staff_minutes": staff_min.astype(int), "outcome": outcome}).sort_values("date").to_csv("data/booking_enquiries_2026H1.csv", index=False)
print("rows:", n)
