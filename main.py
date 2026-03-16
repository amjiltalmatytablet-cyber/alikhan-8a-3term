import streamlit as st
import plotly.graph_objects as go
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Green Kazakhstan 2060", layout="wide")

# Theme Colors
ECO_GREEN = "#2ECC71"
INDUSTRIAL_GREY = "#7F8C8D"

st.title("🟢 Энергетика: Жасыл Қазақстан (Energy Mix 2060)")
st.markdown("---")

# 1. Gauge Charts Section (Current Energy Mix)
st.header("1. Ағымдағы энергия көздері (Gauge Charts)")
col1, col2, col3 = st.columns(3)

def create_gauge(label, value, color):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={'text': label},
        gauge={'axis': {'range': [0, 100]},
               'bar': {'color': color},
               'steps': [{'range': [0, 100], 'color': "#EAECEE"}]}
    ))
    fig.update_layout(height=300)
    return fig

col1.plotly_chart(create_gauge("Көмір (Coal)", 70, INDUSTRIAL_GREY), use_container_width=True)
col2.plotly_chart(create_gauge("Газ (Gas)", 20, "#BDC3C7"), use_container_width=True)
col3.plotly_chart(create_gauge("ЖЭК (Renewables)", 10, ECO_GREEN), use_container_width=True)

# 2. Waterfall Chart Section (CO2 Reduction)
st.header("2. CO2 бөлінуін азайту болжамы (Waterfall Chart)")
wf_data = {
    "Measure": ["2024 Base", "Coal Modernization", "Renewable Growth", "Nuclear/Hydrogen", "CCUS Tech", "2060 Net Zero"],
    "Value": [350, -40, -90, -120, -100, 0]
}

fig_wf = go.Figure(go.Waterfall(
    name="CO2 Path", orientation="v",
    measure=["absolute", "relative", "relative", "relative", "relative", "total"],
    x=wf_data["Measure"],
    y=wf_data["Value"],
    connector={"line": {"color": INDUSTRIAL_GREY}},
    increasing={"marker": {"color": INDUSTRIAL_GREY}},
    decreasing={"marker": {"color": ECO_GREEN}},
    totals={"marker": {"color": "#27AE60"}}
))
fig_wf.update_layout(title="Carbon Neutrality Roadmap (Million Tons CO2)")
st.plotly_chart(fig_wf, use_container_width=True)

# 3. Map Section (Station Locations)
st.header("3. Күн және Жел станцияларының картасы")
# Dummy coordinates for major hubs
map_data = pd.DataFrame({
    'lat': [44.8, 43.2, 51.1, 44.5],
    'lon': [68.3, 76.8, 71.4, 50.2],
    'type': ['Solar (South)', 'Wind (Almaty)', 'Wind (North)', 'Solar (West)']
})
st.map(map_data)

# 4. Scenario Simulator (NPP)
st.header("4. 'Scenario Simulator' (АЭС тиімділігі)")
with st.expander("Атом электр станциясының әсерін есептеу"):
    capacity = st.slider("АЭС қуаттылығы (ГВт)", 0.0, 4.8, 2.4, step=1.2)
    
    # Simple logic for economic impact
    co2_saved = capacity * 4.2  # Approx 4.2M tons per 1.2GW
    coal_replaced = capacity * 8.5 # Approx 8.5M tons coal
    
    res_col1, res_col2 = st.columns(2)
    res_col1.metric("CO2 азаюы (жыл сайын)", f"{co2_saved:.1f} млн т")
    res_col2.metric("Көмірді алмастыру", f"{coal_replaced:.1f} млн т")
    
    if capacity > 0:
        st.success(f"АЭС базалық қуат ретінде {capacity} ГВт энергия беріп, жүйені тұрақтандырады.")

st.sidebar.info("Бұл модель Қазақстанның 2060 стратегиясын визуализациялау үшін жасалған.")