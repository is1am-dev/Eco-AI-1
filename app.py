from dotenv import load_dotenv
import os
import streamlit as st
import pandas as pd
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    st.error(
        "OPENROUTER_API_KEY was not found. "
        "Make sure your .env file is in the same folder as app.py."
    )
    st.stop()

client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

st.set_page_config(
    page_title="EcoAI",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 EcoAI")
st.caption("Smart resource consumption analysis")

cities = [
    "Astana", "Almaty", "Shymkent",
    "Abay", "Aktau", "Aktobe", "Arkalyk", "Atyrau",
    "Baikonur", "Balqash", "Ekibastuz", "Esik", "Janaozen",
    "Jarkent", "Jezkazgan", "Karaganda", "Kaskelen", "Kentau",
    "Kokshetau", "Kostanay", "Kyzylorda", "Lisakovsk", "Pavlodar",
    "Petropavlovsk", "Ridder", "Rudny", "Saran", "Satpayev",
    "Schuchinsk", "Semey", "Stepnogorsk", "Taldykorgan", "Taraz",
    "Tekeli", "Temirtau", "Turkistan", "Oral",
    "Ust-Kamenogorsk"
]

regions = [
    "Abay Region",
    "Akmola Region",
    "Aktobe Region",
    "Almaty Region",
    "Atyrau Region",
    "West Kazakhstan Region",
    "Zhambyl Region",
    "Zhetisu Region",
    "Karaganda Region",
    "Kostanay Region",
    "Kyzylorda Region",
    "Mangystau Region",
    "Pavlodar Region",
    "North Kazakhstan Region",
    "Turkistan Region",
    "Ulytau Region",
    "East Kazakhstan Region"
]

st.header("👤 About you")

col1, col2 = st.columns(2)

with col1:
    user_type = st.selectbox(
        "User type",
        ["🏠 Household", "🏫 School", "🏪 Small business"]
    )

with col2:
    location_type = st.selectbox(
        "Location type",
        ["City", "Region (Oblast)"]
    )

if location_type == "City":
    location = st.selectbox("City", cities)
else:
    location = st.selectbox("Region", regions)

st.divider()

st.header("📥 Resource consumption")

st.subheader("💧 Water")

water_price = st.number_input(
    "Water tariff (₸ / m³)",
    min_value=0.0,
    value=0.0,
    step=0.1
)

water_current = st.number_input(
    "Current month consumption (m³)",
    min_value=0.0,
    value=0.0,
    step=0.1
)

water_previous = st.number_input(
    "Previous month consumption (m³)",
    min_value=0.0,
    value=0.0,
    step=0.1
)

st.subheader("⚡ Electricity")

electricity_price = st.number_input(
    "Electricity tariff (₸ / kWh)",
    min_value=0.0,
    value=0.0,
    step=0.1
)

electricity_current = st.number_input(
    "Current month consumption (kWh)",
    min_value=0.0,
    value=0.0,
    step=1.0
)

electricity_previous = st.number_input(
    "Previous month consumption (kWh)",
    min_value=0.0,
    value=0.0,
    step=1.0
)

st.subheader("🔥 Heating")

heating_source = st.selectbox(
    "Heating source",
    [
        "None",
        "District heating",
        "Natural gas",
        "Coal",
        "Electric heating"
    ]
)

heating_price = 0.0
heating_current = 0.0
heating_previous = 0.0
heating_unit = ""

if heating_source != "None":
    if heating_source == "Coal":
        heating_unit = "kg"
    elif heating_source == "Natural gas":
        heating_unit = "m³"
    elif heating_source == "District heating":
        heating_unit = "Gcal"
    else:
        heating_unit = "kWh"

    heating_price = st.number_input(
        f"{heating_source} tariff (₸ / {heating_unit})",
        min_value=0.0,
        value=0.0,
        step=0.1
    )

    heating_current = st.number_input(
        f"Current month ({heating_unit})",
        min_value=0.0,
        value=0.0,
        step=0.1
    )

    heating_previous = st.number_input(
        f"Previous month ({heating_unit})",
        min_value=0.0,
        value=0.0,
        step=0.1
    )

st.caption(
    "Tariffs should be taken from the applicable official tariff "
    "publication for the user's location and consumer category."
)

st.link_button(
    "Official Kazakhstan tariff information",
    "https://www.gov.kz/memleket/entities/krem/documents"
)

st.divider()

water_cost = water_price * water_current
electricity_cost = electricity_price * electricity_current
heating_cost = heating_price * heating_current

previous_water_cost = water_price * water_previous
previous_electricity_cost = electricity_price * electricity_previous
previous_heating_cost = heating_price * heating_previous

total_cost = (
    water_cost +
    electricity_cost +
    heating_cost
)

previous_total = (
    previous_water_cost +
    previous_electricity_cost +
    previous_heating_cost
)

st.header("📊 Current expenses")

c1, c2, c3, c4 = st.columns(4)

c1.metric("💧 Water", f"{water_cost:,.0f} ₸")
c2.metric("⚡ Electricity", f"{electricity_cost:,.0f} ₸")
c3.metric("🔥 Heating", f"{heating_cost:,.0f} ₸")
c4.metric("💰 Total", f"{total_cost:,.0f} ₸")

st.subheader("📈 Compared with previous month")

def percentage_change(current, previous):
    if previous == 0:
        return 0.0
    return (current - previous) / previous * 100

water_change = percentage_change(
    water_current,
    water_previous
)

electricity_change = percentage_change(
    electricity_current,
    electricity_previous
)

heating_change = percentage_change(
    heating_current,
    heating_previous
)

total_change = percentage_change(
    total_cost,
    previous_total
)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "💧 Water",
    f"{water_change:+.1f}%"
)

c2.metric(
    "⚡ Electricity",
    f"{electricity_change:+.1f}%"
)

c3.metric(
    "🔥 Heating",
    f"{heating_change:+.1f}%"
)

c4.metric(
    "💰 Total",
    f"{total_change:+.1f}%"
)

st.subheader("🚦 Consumption status")

def status(change):
    if change <= 10:
        return "🟢 Normal"
    elif change <= 20:
        return "🟡 Attention"
    return "🔴 Anomaly"

c1, c2, c3 = st.columns(3)

c1.write(f"💧 Water: **{status(water_change)}**")
c2.write(f"⚡ Electricity: **{status(electricity_change)}**")
c3.write(f"🔥 Heating: **{status(heating_change)}**")

st.divider()

st.header("💸 Cost distribution")

costs = {
    "Water": water_cost,
    "Electricity": electricity_cost
}

if heating_source != "None":
    costs[heating_source] = heating_cost

cost_df = pd.DataFrame(
    {"Cost (₸)": costs.values()},
    index=costs.keys()
)

st.bar_chart(cost_df)

st.header("🎯 Saving target")

target = st.slider(
    "Target reduction in monthly resource expenses (%)",
    min_value=1,
    max_value=30,
    value=10
)

potential_saving = total_cost * target / 100
yearly_saving = potential_saving * 12

c1, c2 = st.columns(2)

c1.metric(
    "Potential monthly saving",
    f"{potential_saving:,.0f} ₸"
)

c2.metric(
    "Potential yearly saving",
    f"{yearly_saving:,.0f} ₸"
)

st.divider()

st.header("🚨 Analysis")

changes = {
    "Water": water_change,
    "Electricity": electricity_change
}

if heating_source != "None":
    changes[heating_source] = heating_change

largest_increase = max(
    changes,
    key=changes.get
)

largest_change = changes[largest_increase]

if largest_change > 20:
    st.error(
        f"🔴 {largest_increase} consumption is "
        f"{largest_change:.1f}% above the previous month."
    )
elif largest_change > 10:
    st.warning(
        f"🟡 {largest_increase} consumption increased by "
        f"{largest_change:.1f}%."
    )
else:
    st.success(
        "🟢 No major increase was detected."
    )

st.header("🤖 AI Analysis")

if st.button("Analyze with AI"):
    try:
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=[
                {
                    "role": "user",
                    "content": f"""
You are EcoAI, a resource-efficiency assistant.

User type: {user_type}
Location: {location}

Water consumption change: {water_change:.1f}%
Electricity consumption change: {electricity_change:.1f}%
Heating consumption change: {heating_change:.1f}%

Largest increase: {largest_increase}
Largest increase percentage: {largest_change:.1f}%

Current total resource cost: {total_cost:.0f} KZT
Potential monthly saving: {potential_saving:.0f} KZT

Give:
1. Main issue
2. Possible inefficiencies
3. Three practical recommendations

Use only the provided numerical data.
Do not invent tariffs, consumption values, or savings.
Keep the answer concise and practical.
"""
                }
            ]
        )

        st.write(response.choices[0].message.content)

    except Exception as e:
        st.error(f"AI request failed: {e}")
        st.header("🤖 EcoAI recommendation")

if largest_increase == "Electricity" and electricity_change > 10:

    st.info(
        "⚡ Possible inefficiencies:\n\n"
        "• equipment operating outside necessary hours\n\n"
        "• unnecessary lighting\n\n"
        "• inefficient appliances or equipment\n\n"
        "• equipment being left switched on"
    )

elif largest_increase == "Water" and water_change > 10:

    st.info(
        "💧 Possible inefficiencies:\n\n"
        "• leaking taps or pipes\n\n"
        "• excessive water consumption\n\n"
        "• inefficient equipment\n\n"
        "• unusually high water usage"
    )

elif largest_increase == "Coal" and heating_change > 10:

    st.info(
        "🔥 Possible inefficiencies:\n\n"
        "• poor building insulation\n\n"
        "• heat loss through windows or doors\n\n"
        "• excessive heating\n\n"
        "• inefficient heating equipment"
    )

elif largest_increase == "Natural gas" and heating_change > 10:

    st.info(
        "🔥 Possible inefficiencies:\n\n"
        "• heat loss\n\n"
        "• poor insulation\n\n"
        "• excessive heating\n\n"
        "• inefficient heating equipment"
    )

elif largest_increase == "District heating" and heating_change > 10:

    st.info(
        "🔥 Possible inefficiencies:\n\n"
        "• heat loss\n\n"
        "• poor insulation\n\n"
        "• inefficient temperature control\n\n"
        "• excessive heating"
    )

elif largest_increase == "Electric heating" and heating_change > 10:

    st.info(
        "🔥 Possible inefficiencies:\n\n"
        "• poor insulation\n\n"
        "• heat loss\n\n"
        "• excessive heating\n\n"
        "• inefficient electric heaters"
    )

else:

    st.info(
        "No significant inefficiency signal was detected. "
        "Continue monitoring resource consumption."
    )

st.divider()

st.header("📈 Historical data")

historical_data = {
    "Month": [
        "Previous month",
        "Current month"
    ],
    "Water (m³)": [
        water_previous,
        water_current
    ],
    "Electricity (kWh)": [
        electricity_previous,
        electricity_current
    ]
}

if heating_source != "None":
    historical_data[
        f"{heating_source} ({heating_unit})"
    ] = [
        heating_previous,
        heating_current
    ]

historical_df = pd.DataFrame(
    historical_data
)

st.dataframe(
    historical_df,
    use_container_width=True
)

st.line_chart(
    historical_df.set_index("Month")
)

st.subheader("📥 Export data")

csv = historical_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download current data",
    data=csv,
    file_name="ecoai_data.csv",
    mime="text/csv"
)

st.divider()

st.write("NextGen Team, 2026")