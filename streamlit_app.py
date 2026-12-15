"""Interactive dashboard for the Community Library Room Booking business analysis case study.
Data is synthetic and created for portfolio purposes."""
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="BA Portfolio – Booking Analysis", page_icon="📊", layout="wide")
BLUE = "#1F4E79"
STAFF_RATE = 50  # loaded hourly staff cost used in the business case


@st.cache_data
def load():
    df = pd.read_csv("data/booking_enquiries_2026H1.csv", parse_dates=["date"])
    df["month"] = df["date"].dt.to_period("M").dt.to_timestamp()
    return df


df = load()

st.title("📊 Community Library Room Booking – Current State Analysis")
st.caption("Business Analyst portfolio by **Aysha Ijaz Khan** · Synthetic data (fictional organisation) · "
           "[View the full case study on GitHub](https://github.com/ayshakhan23/business-analyst-portfolio)")

with st.sidebar:
    st.header("Filters")
    branches = st.multiselect("Branch", sorted(df.branch.unique()), default=sorted(df.branch.unique()))
    channels = st.multiselect("Channel", sorted(df.channel.unique()), default=sorted(df.channel.unique()))
    rooms = st.multiselect("Room type", sorted(df.room_type.unique()), default=sorted(df.room_type.unique()))
    st.divider()
    st.header("Scenario")
    shift = st.slider("Share of phone, email and walk-in bookings moved to self-service", 0, 100, 60, 5,
                      help="Used to estimate staff time saved by the recommended online booking system.")

f = df[df.branch.isin(branches) & df.channel.isin(channels) & df.room_type.isin(rooms)]
if f.empty:
    st.warning("No data for this selection. Adjust the filters.")
    st.stop()

hours = f.staff_minutes.sum() / 60
saved = f[f.channel != "Web form"].staff_minutes.sum() * shift / 100 / 60 * 2  # per year

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Booking enquiries", f"{len(f):,}")
c2.metric("Avg days to confirm", f"{f.days_to_confirm.mean():.1f}")
c3.metric("Double-bookings", f"{(f.outcome == 'Double-booked').sum()}", f"{(f.outcome == 'Double-booked').mean():.1%}", delta_color="off")
c4.metric("No-show rate", f"{(f.outcome == 'No-show').mean():.1%}")
c5.metric("Staff hours (6 months)", f"{hours:,.0f}")

st.success(f"**Business case:** moving {shift}% of assisted bookings online would save about "
           f"**{saved:,.0f} staff hours a year** (≈ ${saved * STAFF_RATE:,.0f} at ${STAFF_RATE}/hr) for this selection.")

left, right = st.columns(2)
ch = f.groupby("channel", as_index=False).agg(days=("days_to_confirm", "mean"), enquiries=("enquiry_id", "count"))
left.plotly_chart(px.bar(ch.sort_values("days"), x="days", y="channel", orientation="h", text_auto=".1f",
                         title="Average business days to confirm, by channel", color_discrete_sequence=[BLUE])
                  .update_layout(xaxis_title="Days", yaxis_title=None), width="stretch")
oc = f.outcome.value_counts().reset_index()
right.plotly_chart(px.bar(oc, x="count", y="outcome", orientation="h", text_auto=True, title="Booking outcomes",
                          color_discrete_sequence=[BLUE]).update_layout(xaxis_title="Bookings", yaxis_title=None),
                   width="stretch")

left, right = st.columns(2)
m = f.groupby("month", as_index=False).enquiry_id.count()
left.plotly_chart(px.line(m, x="month", y="enquiry_id", markers=True, title="Enquiries per month",
                          color_discrete_sequence=[BLUE]).update_layout(xaxis_title=None, yaxis_title="Enquiries"),
                  width="stretch")
br = f.groupby("branch", as_index=False).agg(hours=("staff_minutes", lambda s: s.sum() / 60))
right.plotly_chart(px.bar(br.sort_values("hours"), x="hours", y="branch", orientation="h", text_auto=".0f",
                          title="Staff hours spent on bookings, by branch", color_discrete_sequence=[BLUE])
                   .update_layout(xaxis_title="Hours", yaxis_title=None), width="stretch")

st.subheader("Key insights")
worst = ch.sort_values("days").iloc[-1]
st.markdown(f"""
- **{worst.channel}** is the slowest channel, averaging **{worst.days:.1f} business days** to confirm a booking.
- **{(f.outcome == 'Double-booked').sum()} double-bookings** show the shared spreadsheet cannot prevent conflicts, so a system with real-time availability is a *Must-have* requirement.
- A **{(f.outcome == 'No-show').mean():.0%} no-show rate** supports automated reminders and one-click cancellation.
- These findings trace to objectives OBJ-1 to OBJ-4 in the [business case](https://github.com/ayshakhan23/business-analyst-portfolio/blob/main/docs/01-business-case.md).
""")

with st.expander("View the underlying data"):
    st.dataframe(f.drop(columns="month"), width="stretch", hide_index=True)
    st.download_button("Download as CSV", f.drop(columns="month").to_csv(index=False), "booking_data.csv")
