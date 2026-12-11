import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import date, timedelta
from pathlib import Path


st.set_page_config(
    page_title="OrderAI",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)


st.markdown(
    """
    <style>
        :root {
            --navy: #0B1F3A;
            --blue: #2563EB;
            --light-blue: #EFF6FF;
            --border: #DFE7F2;
        }
        .stApp {
            background-color: #F5F7FB;
        }
        [data-testid="stSidebar"] {
            background: #0B1F3A;
        }
        [data-testid="stSidebar"] * {
            color: #FFFFFF;
        }
        [data-testid="stSidebar"] .stRadio > label {
            color: #B8C7DD;
            font-size: 13px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.6px;
            margin-bottom: 8px;
        }
        [data-testid="stSidebar"] div[role="radiogroup"] label {
            background: transparent;
            border-radius: 8px;
            padding: 9px 12px;
            margin: 3px 0;
        }
        [data-testid="stSidebar"] div[role="radiogroup"] label:hover {
            background: rgba(255, 255, 255, 0.08);
        }
        [data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
            background: #2563EB;
        }
        [data-testid="stSidebar"] div[role="radiogroup"] label p {
            font-size: 14px;
        }
        [data-testid="stHeader"] {
            background: transparent;
        }
        #MainMenu, footer {
            visibility: hidden;
        }
        .main-title {
            color: #0B1F3A;
            font-size: 28px;
            font-weight: 800;
            margin: 2px 0 0 0;
        }
        .subtitle {
            color: #77869A;
            font-size: 14px;
            margin-bottom: 18px;
        }
        .brand {
            display: flex;
            align-items: center;
            gap: 10px;
            margin: 8px 4px 24px 4px;
        }
        .brand-mark {
            width: 38px;
            height: 38px;
            border-radius: 9px;
            background: #2563EB;
            display: grid;
            place-items: center;
            font-size: 20px;
        }
        .brand-name {
            font-size: 21px;
            font-weight: 800;
            letter-spacing: -0.3px;
        }
        [data-testid="stMetric"] {
            background: #FFFFFF;
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 16px 18px;
            box-shadow: 0 3px 12px rgba(11, 31, 58, 0.04);
        }
        [data-testid="stMetricLabel"] {
            color: #687790;
            font-size: 13px;
            font-weight: 700;
        }
        [data-testid="stMetricValue"] {
            color: #0B1F3A;
            font-size: 28px;
            font-weight: 800;
        }
        [data-testid="stDataFrame"] {
            border: 1px solid var(--border);
            border-radius: 10px;
            overflow: hidden;
        }
        .block-container {
            padding-top: 2.2rem;
            padding-bottom: 2rem;
        }
        .section-title {
            color: #0B1F3A;
            font-size: 16px;
            font-weight: 800;
            margin: 4px 0 10px 0;
        }
        .insight {
            background: #FFFFFF;
            border: 1px solid var(--border);
            border-left: 4px solid #2563EB;
            border-radius: 10px;
            padding: 14px 16px;
            margin-bottom: 10px;
        }
        .insight strong {
            color: #0B1F3A;
        }
        .risk-high { color: #DC2626; font-weight: 800; }
        .risk-medium { color: #D97706; font-weight: 800; }
        .risk-low { color: #059669; font-weight: 800; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def generate_orders() -> pd.DataFrame:
    import random

    random.seed(42)
    today = date.today()
    customers = [
        "Alma Market", "Nordic Home", "ElectroMax", "MedPharm Polska",
        "GreenFood", "VetroTech", "UrbanModa", "Kopalnia Tekstyliów",
        "MegaSport", "BioTrade",
    ]
    origins = ["Warszawa", "Łódź", "Poznań", "Wrocław", "Katowice", "Gdańsk"]
    destinations = [
        "Warszawa", "Kraków", "Gdańsk", "Wrocław", "Poznań", "Łódź",
        "Szczecin", "Katowice", "Lublin", "Białystok", "Rzeszów",
    ]
    carriers = ["TransPol Logistic", "FastCargo", "NordWay", "Ekspres-PL", "RouteLine"]
    status_choices = [
        "Zrealizowane", "Zrealizowane", "Zrealizowane", "Zrealizowane",
        "W drodze", "W drodze", "W drodze",
        "Zagrożone opóźnieniem", "Zagrożone opóźnieniem",
        "Opóźnione", "Oczekujące",
    ]

    rows = []
    for i in range(180, 0, -1):
        order_date = today - timedelta(days=random.randint(0, 59))
        status = random.choice(status_choices)
        deadline = order_date + timedelta(days=random.choice([2, 3, 4, 5, 7]))

        if status == "Zrealizowane":
            delivered = deadline - timedelta(days=random.choice([0, 0, 0, 1, 1, 2]))
            if random.random() < 0.08:
                delivered = deadline + timedelta(days=random.choice([1, 1, 2]))
            delivered_at = pd.Timestamp(delivered)
            on_time = delivered <= deadline
        else:
            delivered_at = pd.NaT
            on_time = bool(deadline >= today and status == "Zagrożone opóźnieniem") is False

            if status == "Opóźnione":
                deadline = today - timedelta(days=random.randint(1, 5))
                on_time = False
            elif status == "Zagrożone opóźnieniem":
                deadline = today + timedelta(days=random.randint(0, 2))

        cargo_type = random.choice([
            "Towary konsumpcyjne", "Artykuły FMCG", "Elektronika",
            "Farmaceutyki", "Materiały budowlane", "Odzież",
        ])
        order_no = f"OA-{2026}{i:04d}"
        weight = random.randint(120, 18000)
        value = round(weight * random.uniform(3.2, 18.5) + random.randint(250, 4000), 2)

        if status == "Opóźnione":
            risk = random.randint(82, 98)
        elif status == "Zagrożone opóźnieniem":
            risk = random.randint(68, 88)
        elif status == "W drodze":
            risk = random.randint(18, 64)
        else:
            risk = random.randint(0, 24)

        rows.append({
            "Numer zamówienia": order_no,
            "Klient": random.choice(customers),
            "Trasa": f"{random.choice(origins)} → {random.choice(destinations)}",
            "Przewoźnik": random.choice(carriers),
            "Status": status,
            "Data zamówienia": pd.Timestamp(order_date),
            "Termin dostawy": pd.Timestamp(deadline),
            "Data dostawy": delivered_at,
            "Terminowo": on_time,
            "Ryzyko AI (%)": risk,
            "Rodzaj ładunku": cargo_type,
            "Waga (kg)": weight,
            "Wartość (PLN)": value,
        })

    return pd.DataFrame(rows)


@st.cache_data
def get_filtered_orders(start_date: date, end_date: date) -> pd.DataFrame:
    df = generate_orders()
    mask = (
        (df["Data zamówienia"].dt.date >= start_date)
        & (df["Data zamówienia"].dt.date <= end_date)
    )
    return df.loc[mask].copy()


orders = generate_orders()

with st.sidebar:
    st.markdown(
        """
        <div class="brand">
            <div class="brand-mark">📦</div>
            <div class="brand-name">OrderAI</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    page = st.radio(
        "NAWIGACJA",
        ["Panel główny", "Lista zamówień", "Analiza AI", "Raporty"],
        index=0,
    )

    st.markdown("---")
    st.markdown("**Zakres danych**")
    today = date.today()
    date_range = st.date_input(
        "Okres",
        value=(today - timedelta(days=30), today),
        max_value=today,
    )

    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date, end_date = today - timedelta(days=30), today

    st.markdown(
        """
        <div style="position:absolute; bottom:18px; left:20px; color:#93A4BC; font-size:12px;">
            System logistyczny<br>
            Wersja 1.0
        </div>
        """,
        unsafe_allow_html=True,
    )

filtered = get_filtered_orders(start_date, end_date)


def section_title(title: str):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)


def display_kpis(df: pd.DataFrame):
    all_count = len(df)
    completed = int((df["Status"] == "Zrealizowane").sum())
    delayed = int((df["Status"] == "Opóźnione").sum())
    threatened = int((df["Status"] == "Zagrożone opóźnieniem").sum())

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Wszystkie zamówienia", f"{all_count:,}".replace(",", " "))
    c2.metric("Zrealizowane", f"{completed:,}".replace(",", " "))
    c3.metric("Opóźnione", f"{delayed:,}".replace(",", " "))
    c4.metric("Zagrożone opóźnieniem", f"{threatened:,}".replace(",", " "))


if page == "Panel główny":
    st.markdown('<div class="main-title">Panel główny</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtitle">Aktualny monitoring operacji logistycznych i realizacji dostaw</div>',
        unsafe_allow_html=True,
    )

    display_kpis(filtered)

    st.write("")
    completed = filtered["Status"].eq("Zrealizowane")
    completed_count = int(completed.sum())
    if completed_count:
        on_time_count = int(filtered.loc[completed, "Terminowo"].fillna(False).sum())
        on_time_pct = round(on_time_count / completed_count * 100, 1)
    else:
        on_time_pct = 0.0

    left, right = st.columns([1, 2])
    with left:
        section_title("Procent terminowych dostaw")
        fig_gauge = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=on_time_pct,
                number={"suffix": "%", "font": {"size": 36, "color": "#0B1F3A"}},
                gauge={
                    "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": "#CBD5E1"},
                    "bar": {"color": "#2563EB"},
                    "bgcolor": "white",
                    "borderwidth": 0,
                    "steps": [
                        {"range": [0, 70], "color": "#FEE2E2"},
                        {"range": [70, 90], "color": "#FEF3C7"},
                        {"range": [90, 100], "color": "#DCFCE7"},
                    ],
                    "threshold": {
                        "line": {"color": "#0B1F3A", "width": 3},
                        "thickness": 0.75,
                        "value": 95,
                    },
                },
            )
        )
        fig_gauge.update_layout(
            height=260,
            margin=dict(l=20, r=20, t=25, b=15),
            paper_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig_gauge, use_container_width=True)

    with right:
        section_title("Statusy zamówień")
        status_counts = filtered["Status"].value_counts().reset_index()
        status_counts.columns = ["Status", "Liczba"]
        status_colors = {
            "Zrealizowane": "#2563EB",
            "W drodze": "#60A5FA",
            "Zagrożone opóźnieniem": "#F59E0B",
            "Opóźnione": "#EF4444",
            "Oczekujące": "#94A3B8",
        }
        fig_pie = px.pie(
            status_counts,
            names="Status",
            values="Liczba",
            hole=0.58,
            color="Status",
            color_discrete_map=status_colors,
        )
        fig_pie.update_traces(
            textposition="outside",
            textfont={"size": 12},
            marker={"line": {"color": "#FFFFFF", "width": 2}},
        )
        fig_pie.update_layout(
            height=260,
            margin=dict(l=10, r=10, t=10, b=10),
            legend=dict(orientation="h", y=-0.12, x=0.5, xanchor="center", font={"size": 11}),
            paper_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    section_title("Zamówienia w czasie")
    timeline = (
        filtered.groupby(filtered["Data zamówienia"].dt.date)
        .size()
        .rename("Liczba zamówień")
        .reset_index()
    )
    timeline.columns = ["Data", "Liczba zamówień"]
    fig_bar = px.bar(
        timeline,
        x="Data",
        y="Liczba zamówień",
        labels={"Data": "Data", "Liczba zamówień": "Liczba zamówień"},
        color_discrete_sequence=["#2563EB"],
    )
    fig_bar.update_layout(
        height=300,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        bargap=0.35,
        xaxis={"gridcolor": "rgba(0,0,0,0)", "tickformat": "%d.%m"},
        yaxis={"gridcolor": "#E7EDF5", "zeroline": False},
    )
    st.plotly_chart(fig_bar, use_container_width=True)

    section_title("Przykładowe zamówienia")
    table_columns = [
        "Numer zamówienia", "Klient", "Trasa", "Przewoźnik",
        "Status", "Termin dostawy", "Ryzyko AI (%)",
    ]
    table = filtered[table_columns].head(12).copy()
    table["Termin dostawy"] = table["Termin dostawy"].dt.strftime("%d.%m.%Y")
    st.dataframe(table, use_container_width=True, hide_index=True)


elif page == "Lista zamówień":
    st.markdown('<div class="main-title">Lista zamówień</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtitle">Pełny rejestr zamówień logistycznych z filtrami operacyjnymi</div>',
        unsafe_allow_html=True,
    )

    display_kpis(filtered)
    st.write("")

    f1, f2, f3 = st.columns([2, 2, 2])
    with f1:
        status_filter = st.multiselect(
            "Status",
            sorted(filtered["Status"].unique()),
            default=[],
        )
    with f2:
        carrier_filter = st.multiselect(
            "Przewoźnik",
            sorted(filtered["Przewoźnik"].unique()),
            default=[],
        )
    with f3:
        search = st.text_input("Szukaj klienta lub numeru zamówienia")

    list_df = filtered.copy()
    if status_filter:
        list_df = list_df[list_df["Status"].isin(status_filter)]
    if carrier_filter:
        list_df = list_df[list_df["Przewoźnik"].isin(carrier_filter)]
    if search:
        mask = (
            list_df["Klient"].str.contains(search, case=False, na=False)
            | list_df["Numer zamówienia"].str.contains(search, case=False, na=False)
        )
        list_df = list_df[mask]

    list_df = list_df[
        [
            "Numer zamówienia", "Klient", "Trasa", "Przewoźnik",
            "Status", "Data zamówienia", "Termin dostawy",
            "Waga (kg)", "Wartość (PLN)", "Ryzyko AI (%)",
        ]
    ].copy()
    list_df["Data zamówienia"] = list_df["Data zamówienia"].dt.strftime("%d.%m.%Y")
    list_df["Termin dostawy"] = list_df["Termin dostawy"].dt.strftime("%d.%m.%Y")

    st.dataframe(list_df, use_container_width=True, hide_index=True, height=520)
    st.download_button(
        "Eksportuj listę do CSV",
        data=list_df.to_csv(index=False).encode("utf-8-sig"),
        file_name=f"orderai_zamowienia_{today.isoformat()}.csv",
        mime="text/csv",
    )


elif page == "Analiza AI":
    st.markdown('<div class="main-title">Analiza AI</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtitle">Wczesne wykrywanie ryzyka opóźnienia i rekomendacje operacyjne</div>',
        unsafe_allow_html=True,
    )

    risk_df = filtered.sort_values("Ryzyko AI (%)", ascending=False).copy()
    high_risk = risk_df[risk_df["Ryzyko AI (%)"] >= 70]
    medium_risk = risk_df[(risk_df["Ryzyko AI (%)"] >= 40) & (risk_df["Ryzyko AI (%)"] < 70)]

    k1, k2, k3 = st.columns(3)
    k1.metric("Wysokie ryzyko", len(high_risk))
    k2.metric("Średnie ryzyko", len(medium_risk))
    k3.metric("Średnie ryzyko floty", f"{risk_df['Ryzyko AI (%)'].mean():.1f}%")

    st.write("")
    section_title("Najważniejsze rekomendacje")
    top_delayed = risk_df.head(3)
    for _, row in top_delayed.iterrows():
        risk = int(row["Ryzyko AI (%)"])
        level = "wysoki" if risk >= 70 else ("średni" if risk >= 40 else "niski")
        st.markdown(
            f"""
            <div class="insight">
                <strong>Zamówienie {row["Numer zamówienia"]}</strong> —
                ryzyko {level}: <b>{risk}%</b>. Trasa: {row["Trasa"]}.
                Zalecenie: skontaktować się z przewoźnikiem i potwierdzić godzinę dostawy.
            </div>
            """,
            unsafe_allow_html=True,
        )

    section_title("Zamówienia wymagające działania")
    action_df = risk_df[
        ["Numer zamówienia", "Klient", "Trasa", "Przewoźnik", "Status", "Termin dostawy", "Ryzyko AI (%)"]
    ].head(20).copy()
    action_df["Termin dostawy"] = action_df["Termin dostawy"].dt.strftime("%d.%m.%Y")
    st.dataframe(action_df, use_container_width=True, hide_index=True)


else:
    st.markdown('<div class="main-title">Raporty</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtitle">Podsumowanie realizacji i wydajności przewoźników w wybranym okresie</div>',
        unsafe_allow_html=True,
    )

    display_kpis(filtered)
    st.write("")

    section_title("Wydajność przewoźników")
    carrier_report = (
        filtered.groupby("Przewoźnik")
        .agg(
            Zamówienia=("Numer zamówienia", "count"),
            Zrealizowane=("Status", lambda s: int(s.eq("Zrealizowane").sum())),
            Opóźnione=("Status", lambda s: int(s.eq("Opóźnione").sum())),
            Średnie_ryzyko=("Ryzyko AI (%)", "mean"),
        )
        .reset_index()
    )
    carrier_report["Wskaźnik realizacji"] = (
        carrier_report["Zrealizowane"] / carrier_report["Zamówienia"] * 100
    ).round(1)
    carrier_report["Średnie_ryzyko"] = carrier_report["Średnie_ryzyko"].round(1)
    carrier_report = carrier_report.rename(
        columns={
            "Przewoźnik": "Przewoźnik",
            "Zamówienia": "Zamówienia",
            "Zrealizowane": "Zrealizowane",
            "Opóźnione": "Opóźnione",
            "Średnie_ryzyko": "Średnie ryzyko (%)",
        }
    )

    c1, c2 = st.columns([3, 2])
    with c1:
        st.dataframe(carrier_report, use_container_width=True, hide_index=True)
    with c2:
        fig_carriers = px.bar(
            carrier_report,
            x="Wskaźnik realizacji",
            y="Przewoźnik",
            orientation="h",
            color="Wskaźnik realizacji",
            color_continuous_scale=["#93C5FD", "#2563EB", "#0B1F3A"],
            range_color=[0, 100],
        )
        fig_carriers.update_layout(
            height=300,
            margin=dict(l=10, r=10, t=10, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            coloraxis_showscale=False,
            xaxis={"range": [0, 100], "title": "Wskaźnik realizacji (%)", "gridcolor": "#E7EDF5"},
            yaxis={"title": None},
        )
        st.plotly_chart(fig_carriers, use_container_width=True)

    section_title("Podsumowanie statusów")
    status_report = (
        filtered.groupby("Status")
        .agg(
            Liczba=("Numer zamówienia", "count"),
            Ładunek_kg=("Waga (kg)", "sum"),
            Wartość_PLN=("Wartość (PLN)", "sum"),
        )
        .reset_index()
    )
    status_report["Wartość_PLN"] = status_report["Wartość_PLN"].round(2)
    status_report = status_report.rename(
        columns={"Ładunek_kg": "Ładunek (kg)", "Wartość_PLN": "Wartość (PLN)"}
    )
    st.dataframe(status_report, use_container_width=True, hide_index=True)

    st.download_button(
        "Pobierz raport CSV",
        data=filtered.to_csv(index=False).encode("utf-8-sig"),
        file_name=f"orderai_raport_{today.isoformat()}.csv",
        mime="text/csv",
    )