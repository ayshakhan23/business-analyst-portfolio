"""Analyse current-state booking performance to build the evidence base for the business case."""
import pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
df = pd.read_csv("data/booking_enquiries_2026H1.csv", parse_dates=["date"])
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
C = "#1F4E79"
out = []
# 1 channel mix and speed
ch = df.groupby("channel").agg(enquiries=("enquiry_id", "count"), avg_days=("days_to_confirm", "mean"),
                               avg_staff_min=("staff_minutes", "mean")).sort_values("enquiries", ascending=False).round(1)
out.append("## Enquiries by channel\n\n" + ch.to_markdown())
fig, ax = plt.subplots(figsize=(6, 3.2)); ax.bar(ch.index, ch["avg_days"], color=C)
ax.set_title("Average business days to confirm a booking, by channel"); ax.set_ylabel("Days")
for i, v in enumerate(ch["avg_days"]): ax.text(i, v + 0.05, f"{v}", ha="center")
fig.tight_layout(); fig.savefig("images/days_to_confirm_by_channel.png", dpi=150)
# 2 outcomes
oc = df["outcome"].value_counts(normalize=True).mul(100).round(1)
out.append("## Booking outcomes (%)\n\n" + oc.to_frame("percent").to_markdown())
fig, ax = plt.subplots(figsize=(6, 3.2)); ax.barh(oc.index[::-1], oc.values[::-1], color=C)
ax.set_title("Booking outcomes, Jan–Jun 2026 (%)"); fig.tight_layout(); fig.savefig("images/booking_outcomes.png", dpi=150)
# 3 monthly volume
m = df.set_index("date").resample("MS")["enquiry_id"].count()
fig, ax = plt.subplots(figsize=(6, 3.2)); ax.plot(m.index.strftime("%b"), m.values, marker="o", color=C)
ax.set_title("Booking enquiries per month"); fig.tight_layout(); fig.savefig("images/monthly_volume.png", dpi=150)
# 4 staff effort and benefit estimate
hrs = df["staff_minutes"].sum() / 60
manual = df[df["channel"] != "Web form"]
saving = manual["staff_minutes"].sum() * 0.6 / 60
out.append(f"## Staff effort\n\n- Total staff time handling bookings: **{hrs:,.0f} hours** in six months\n"
           f"- Estimated saving if 60% of phone, email and walk-in bookings move to self-service: **{saving:,.0f} hours per six months** (about {saving*2:,.0f} hours a year)\n"
           f"- Double-bookings: **{(df.outcome=='Double-booked').sum()}** in six months; no-shows: **{(df.outcome=='No-show').sum()}**")
open("analysis/findings.md", "w").write("# Data analysis findings (synthetic data)\n\n" + "\n\n".join(out) + "\n")
print("\n\n".join(out))
