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


ALLOWED_STATUSES = [
    "Zrealizowane",
    "W drodze",
    "Zagrożone opóźnieniem",
    "Opóźnione",
    "Oczekujące",
]

ORDER_COLUMNS = [
    "Numer zamówienia",
    "Klient",
    "Trasa",
    "Przewoźnik",
    "Status",
    "Data zamówienia",
    "Termin dostawy",
    "Data dostawy",
    "Terminowo",
    "Ryzyko AI (%)",
    "Rodzaj ładunku",
    "Waga (kg)",
    "Wartość (PLN)",
]

REQUIRED_IMPORT_COLUMNS = [
    "Numer zamówienia",
    "Klient",
    "Trasa",
    "Przewoźnik",
    "Status",
    "Data zamówienia",
    "Termin dostawy",
    "Waga (kg)",
    "Wartość (PLN)",
]

OPTIONAL_IMPORT_COLUMNS = [
    "Data dostawy",
    "Terminowo",
    "Ryzyko AI (%)",
    "Rodzaj ładunku",
]


def normalize_column_name(value: str) -> str:
    import re

    normalized = str(value).strip().lower()
    normalized = normalized.replace("ł", "l").replace("ń", "n").replace("ś", "s")
    normalized = normalized.replace("ź", "z").replace("ż", "z").replace("ą", "a")
    normalized = normalized.replace("ę", "e").replace("ć", "c").replace("ó", "o")
    normalized = normalized.replace("ł", "l")
    normalized = re.sub(r"[^a-z0-9]+", "", normalized)
    return normalized


def suggest_column_mapping(source_columns: list[str]) -> dict[str, str | None]:
    aliases = {
        "Numer zamówienia": ["numerzamowienia", "nrzamowienia", "orderid", "ordernumber", "numer"],
        "Klient": ["klient", "customer", "nazwa klienta", "nazwa firmy"],
        "Trasa": ["trasa", "route", "trasa dostawy"],
        "Przewoźnik": ["przewoznik", "carrier", "firma przewoznika"],
        "Status": ["status", "statuszamowienia", "stan"],
        "Data zamówienia": ["datazamowienia", "datarozpoczecia", "orderdate"],
        "Termin dostawy": ["termindostawy", "dataterminudostawy", "deadline", "deliverydeadline"],
        "Data dostawy": ["datadostawy", "deliverydate", "datarealizacji"],
        "Terminowo": ["terminowo", "ontime", "dostawterminowa"],
        "Ryzyko AI (%)": ["ryzykoaiprocent", "ryzyko", "risk", "riskpercent"],
        "Rodzaj ładunku": ["rodzajladunku", "ladunek", "cargotype", "typ ladunku"],
        "Waga (kg)": ["wagakg", "waga", "weight", "weightkg"],
        "Wartość (PLN)": ["wartoscpln", "wartosc", "value", "valuepln", "kwota"],
    }

    mapping = {}
    normalized_sources = {normalize_column_name(col): col for col in source_columns}
    for target in ORDER_COLUMNS:
        candidates = aliases[target] + [normalize_column_name(target)]
        candidates = [normalize_column_name(candidate) for candidate in candidates]
        match = next((normalized_sources[candidate] for candidate in candidates if candidate in normalized_sources), None)
        mapping[target] = match
    return mapping


def parse_boolean(value) -> bool | None:
    if pd.isna(value):
        return None
    if isinstance(value, bool):
        return value
    normalized = str(value).strip().lower()
    if normalized in {"true", "tak", "t", "1", "yes", "prawda"}:
        return True
    if normalized in {"false", "nie", "n", "0", "no"}:
        return False
    return None


def parse_imported_number(value) -> float:
    if pd.isna(value):
        return float("nan")
    if isinstance(value, (int, float)):
        return float(value)
    cleaned = (
        str(value).strip()
        .replace("\u00a0", "")
        .replace(" ", "")
        .replace("PLN", "")
        .replace("zł", "")
        .replace("%", "")
    )
    if "," in cleaned and "." not in cleaned:
        cleaned = cleaned.replace(",", ".")
    elif "," in cleaned and "." in cleaned:
        cleaned = cleaned.replace(".", "").replace(",", ".")
    try:
        return float(cleaned)
    except ValueError:
        return float("nan")


def validate_import(mapped: pd.DataFrame, existing_orders: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    errors = []
    validated = mapped.copy()

    for column in REQUIRED_IMPORT_COLUMNS:
        missing = validated[column].isna() | validated[column].astype(str).str.strip().eq("")
        for row_number in validated.index[missing].tolist():
            errors.append(f"Wiersz {row_number + 2}: pole wymagane „{column}” jest puste.")

    status_invalid = ~validated["Status"].isin(ALLOWED_STATUSES)
    for row_number in validated.index[status_invalid].tolist():
        value = validated.loc[row_number, "Status"]
        errors.append(f"Wiersz {row_number + 2}: nieprawidłowy status „{value}”.")

    for column in ["Data zamówienia", "Termin dostawy", "Data dostawy"]:
        if column not in validated:
            continue
        source = validated[column]
        parsed = pd.to_datetime(source, errors="coerce", dayfirst=True)
        if column == "Data dostawy":
            parsed_mask = source.notna() & parsed.isna()
        else:
            parsed_mask = parsed.isna()
        for row_number in parsed.index[parsed_mask].tolist():
            errors.append(f"Wiersz {row_number + 2}: nieprawidłowa data w kolumnie „{column}”.")
        validated[column] = parsed

    weight = validated["Waga (kg)"].map(parse_imported_number)
    weight_invalid = weight.isna() | (weight < 0)
    for row_number in weight.index[weight_invalid].tolist():
        errors.append(f"Wiersz {row_number + 2}: „Waga (kg)” musi być liczbą nieujemną.")
    validated["Waga (kg)"] = weight

    value = validated["Wartość (PLN)"].map(parse_imported_number)
    value_invalid = value.isna() | (value < 0)
    for row_number in value.index[value_invalid].tolist():
        errors.append(f"Wiersz {row_number + 2}: „Wartość (PLN)” musi być liczbą nieujemną.")
    validated["Wartość (PLN)"] = value

    risk = validated["Ryzyko AI (%)"].map(parse_imported_number)
    risk_invalid = risk.notna() & ((risk < 0) | (risk > 100))
    for row_number in risk.index[risk_invalid].tolist():
        errors.append(f"Wiersz {row_number + 2}: „Ryzyko AI (%)” musi mieścić się w zakresie 0–100.")
    risk = risk.where(risk.notna(), 0).clip(0, 100)
    validated["Ryzyko AI (%)"] = risk.round().astype("Int64")

    validated["Numer zamówienia"] = validated["Numer zamówienia"].astype("string").str.strip()
    duplicated_in_file = validated["Numer zamówienia"].duplicated(keep=False)
    for row_number in validated.index[duplicated_in_file].tolist():
        order_number = validated.loc[row_number, "Numer zamówienia"]
        errors.append(f"Wiersz {row_number + 2}: duplikat numeru zamówienia „{order_number}”.")

    existing_numbers = set(existing_orders["Numer zamówienia"].dropna().astype(str).str.strip())
    duplicated_existing = validated["Numer zamówienia"].astype(str).isin(existing_numbers)
    for row_number in validated.index[duplicated_existing].tolist():
        order_number = validated.loc[row_number, "Numer zamówienia"]
        errors.append(f"Wiersz {row_number + 2}: numer zamówienia „{order_number}” już istnieje.")

    if "Data dostawy" in validated:
        validated["Data dostawy"] = validated["Data dostawy"].where(validated["Data dostawy"].notna(), pd.NaT)
    else:
        validated["Data dostawy"] = pd.NaT

    if "Terminowo" in validated:
        validated["Terminowo"] = validated["Terminowo"].map(parse_boolean)
    else:
        validated["Terminowo"] = pd.Series(pd.NA, index=validated.index, dtype="boolean")
    auto_terminowo = validated["Terminowo"].isna()
    validated.loc[auto_terminowo, "Terminowo"] = (
        validated.loc[auto_terminowo, "Data dostawy"].notna()
        & (
            validated.loc[auto_terminowo, "Data dostawy"]
            <= validated.loc[auto_terminowo, "Termin dostawy"]
        )
    )
    validated["Terminowo"] = validated["Terminowo"].fillna(False).astype(bool)

    for column in ["Klient", "Trasa", "Przewoźnik", "Rodzaj ładunku"]:
        if column not in validated:
            continue
        validated[column] = validated[column].fillna("").astype(str).str.strip()
    validated["Rodzaj ładunku"] = validated["Rodzaj ładunku"].replace("", "Nie określono")
    validated["Status"] = validated["Status"].fillna("").astype(str).str.strip()

    return validated[ORDER_COLUMNS].copy(), errors


def get_filtered_orders(start_date: date, end_date: date, imported_orders: pd.DataFrame) -> pd.DataFrame:
    df = generate_orders()
    if imported_orders is not None and not imported_orders.empty:
        df = pd.concat([df, imported_orders], ignore_index=True)

    df["Data zamówienia"] = pd.to_datetime(
        df["Data zamówienia"],
        errors="coerce",
        dayfirst=True,
    )
    mask = (
        df["Data zamówienia"].notna()
        & (df["Data zamówienia"].dt.date >= start_date)
        & (df["Data zamówienia"].dt.date <= end_date)
    )
    return df.loc[mask].copy()


if "imported_orders" not in st.session_state:
    st.session_state.imported_orders = pd.DataFrame(columns=ORDER_COLUMNS)
if "import_preview" not in st.session_state:
    st.session_state.import_preview = None
if "order_import_reset_counter" not in st.session_state:
    st.session_state.order_import_reset_counter = 0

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

filtered = get_filtered_orders(
    start_date,
    end_date,
    st.session_state.imported_orders,
)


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

    with st.expander("Import zamówień z pliku CSV lub XLSX", expanded=False):
        reset_counter = st.session_state.order_import_reset_counter
        uploaded_file = st.file_uploader(
            "Wybierz plik",
            type=["csv", "xlsx"],
            key=f"order_import_file_{reset_counter}",
            help="Obsługiwane formaty: CSV oraz Excel XLSX.",
        )

        raw_import = None
        source_columns = []

        if uploaded_file is not None:
            try:
                if uploaded_file.name.lower().endswith(".csv"):
                    sample = uploaded_file.read(4096)
                    uploaded_file.seek(0)
                    sample_text = sample.decode("utf-8-sig", errors="replace")
                    separator = ";"
                    for candidate in [";", ",", "\t"]:
                        if candidate in sample_text:
                            separator = candidate
                            break
                    uploaded_file.seek(0)
                    raw_import = pd.read_csv(
                        uploaded_file,
                        sep=separator,
                        encoding="utf-8-sig",
                    )
                else:
                    excel_file = pd.ExcelFile(uploaded_file, engine="openpyxl")
                    if len(excel_file.sheet_names) == 1:
                        sheet_name = excel_file.sheet_names[0]
                    else:
                        sheet_name = st.selectbox("Arkusz Excel", excel_file.sheet_names)
                    raw_import = pd.read_excel(
                        uploaded_file,
                        sheet_name=sheet_name,
                        engine="openpyxl",
                    )

                raw_import = raw_import.dropna(how="all").copy()
                source_columns = [str(column) for column in raw_import.columns]
                st.caption(f"Wczytano {len(raw_import)} wierszy z {len(source_columns)} kolumn.")
            except Exception as error:
                st.error(f"Nie udało się odczytać pliku: {error}")

        if raw_import is not None:
            if raw_import.empty:
                st.warning("Plik nie zawiera żadnych danych do importu.")
            else:
                suggested_mapping = suggest_column_mapping(source_columns)
                st.markdown('<div class="section-title">Dopasowanie kolumn</div>', unsafe_allow_html=True)

                mapping = {}
                mapping_columns = st.columns(2)
                for index, target in enumerate(ORDER_COLUMNS):
                    options = ["<pomij>"] + source_columns
                    default = suggested_mapping.get(target)
                    default_index = options.index(default) if default in options else 0
                    with mapping_columns[index % 2]:
                        mapping[target] = st.selectbox(
                            target,
                            options,
                            index=default_index,
                            key=f"mapping_{reset_counter}_{uploaded_file.name}_{index}",
                        )

                mapped = pd.DataFrame(index=raw_import.index)
                for target in ORDER_COLUMNS:
                    source = mapping[target]
                    if source == "<pomij>":
                        mapped[target] = pd.NA
                    else:
                        mapped[target] = raw_import[source].copy()

                missing_required = [column for column in REQUIRED_IMPORT_COLUMNS if mapping[column] == "<pomij>"]
                if missing_required:
                    st.error(
                        "Nie można zatwierdzić importu. Nie dopasowano wymaganych kolumn: "
                        + ", ".join(missing_required)
                        + "."
                    )

                combined_existing = pd.concat(
                    [
                        generate_orders(),
                        st.session_state.imported_orders,
                    ],
                    ignore_index=True,
                )
                preview, errors = validate_import(mapped, combined_existing)
                st.session_state.import_preview = preview

                section_title("Podgląd danych")
                st.dataframe(preview, use_container_width=True, hide_index=True)

                if errors:
                    st.error(f"Import zawiera błędy krytyczne ({len(errors)}).")
                    with st.expander("Lista błędów", expanded=False):
                        for error in errors:
                            st.write(f"- {error}")
                else:
                    st.success("Dane przechodzą walidację i mogą zostać zaimportowane.")

                action_cancel, action_confirm = st.columns(2)
                with action_cancel:
                    if st.button("Anuluj import", key="cancel_order_import"):
                        st.session_state.import_preview = None
                        st.session_state.order_import_reset_counter += 1
                        st.rerun()
                with action_confirm:
                    can_confirm = not missing_required and not errors
                    if st.button(
                        "Zatwierdź import",
                        key="confirm_order_import",
                        disabled=not can_confirm,
                    ):
                        imported = preview.copy()
                        unique_new = ~imported["Numer zamówienia"].isin(
                            st.session_state.imported_orders["Numer zamówienia"].dropna()
                            if not st.session_state.imported_orders.empty
                            else []
                        )
                        imported = imported.loc[unique_new].copy()

                        st.session_state.imported_orders = pd.concat(
                            [st.session_state.imported_orders, imported],
                            ignore_index=True,
                        )
                        st.session_state.import_preview = None
                        st.session_state.order_import_reset_counter += 1
                        st.success(f"Zaimportowano {len(imported)} nowych zamówień.")
                        st.rerun()

        if not st.session_state.imported_orders.empty:
            st.caption(
                f"Zaimportowane dane w bieżącej sesji: "
                f"{len(st.session_state.imported_orders)} zamówień."
            )
            if st.button("Usuń importowane dane z sesji", key="clear_order_import"):
                st.session_state.imported_orders = pd.DataFrame(columns=ORDER_COLUMNS)
                st.session_state.import_preview = None
                st.session_state.order_import_reset_counter += 1
                st.rerun()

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