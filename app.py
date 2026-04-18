from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from fpdf import FPDF


st.set_page_config(
    page_title="CloudCost GreenOps Dashboard",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="expanded"
)

PROVIDERS = {
    "AWS": {
        "compute": 0.096,
        "storage": 0.023,
        "transfer": 0.090,
        "scalability": 9.5,
        "performance": 9.2,
        "uptime": 99.95,
        "strength": "Best ecosystem and mature services",
    },
    "Azure": {
        "compute": 0.092,
        "storage": 0.0208,
        "transfer": 0.087,
        "scalability": 9.2,
        "performance": 9.0,
        "uptime": 99.94,
        "strength": "Strong enterprise and Microsoft integration",
    },
    "GCP": {
        "compute": 0.089,
        "storage": 0.0200,
        "transfer": 0.085,
        "scalability": 9.0,
        "performance": 8.9,
        "uptime": 99.95,
        "strength": "Competitive pricing and analytics strength",
    },
}

WORKLOADS = {
    "E-commerce Platform": {
        "compute_hours": 720,
        "storage_gb": 500,
        "transfer_gb": 1200,
        "monthly_tokens_m": 180,
    },
    "AI Chatbot": {
        "compute_hours": 650,
        "storage_gb": 300,
        "transfer_gb": 900,
        "monthly_tokens_m": 420,
    },
    "Video Streaming App": {
        "compute_hours": 840,
        "storage_gb": 2500,
        "transfer_gb": 6000,
        "monthly_tokens_m": 40,
    },
    "SaaS Analytics Tool": {
        "compute_hours": 700,
        "storage_gb": 850,
        "transfer_gb": 1500,
        "monthly_tokens_m": 90,
    },
}

SOFTWARE_TOOLS = [
    ["CloudHealth", "Custom quote", "Multi-cloud governance", "Strong", "Strong"],
    ["Cloudability", "Custom quote", "Reporting and cost analytics", "Strong", "Strong"],
    ["CloudZero", "Custom quote", "Unit economics visibility", "Strong", "Medium-Strong"],
    ["Harness CCM", "Custom quote", "Automation and optimization", "Strong", "Strong"],
    ["Flexera One", "Custom quote", "Governance and enterprise visibility", "Strong", "Strong"],
]


def inject_professional_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        :root {
            --bg: #ecf5ef;
            --surface: #ffffff;
            --surface-soft: #f7fbf8;
            --sidebar: #123b2b;
            --sidebar-2: #0f3325;
            --primary: #1f7a4d;
            --primary-2: #2d9b63;
            --primary-3: #87c7a4;
            --text: #10281e;
            --muted: #567164;
            --line: #d8e6dd;
            --line-2: #c8dad0;
            --success-bg: #edf8f1;
            --info-bg: #eef7f0;
            --warn-bg: #fff6e7;
            --shadow: 0 14px 30px rgba(16, 40, 30, 0.08);
        }

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        .stApp {
            background: var(--bg);
            color: var(--text);
        }

        .block-container {
            max-width: 1400px;
            padding-top: 1.45rem;
            padding-bottom: 2rem;
            padding-left: 1.4rem;
            padding-right: 1.4rem;
        }

        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, var(--sidebar) 0%, var(--sidebar-2) 100%);
            border-right: 1px solid rgba(255,255,255,0.06);
        }

        section[data-testid="stSidebar"] * {
            color: #f5fff8 !important;
        }

        section[data-testid="stSidebar"] .stMarkdown h2,
        section[data-testid="stSidebar"] .stMarkdown h3,
        section[data-testid="stSidebar"] label {
            color: #ffffff !important;
            font-weight: 700 !important;
        }

        section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
            min-height: 48px !important;
            background: #1c5a3f !important;
            border: 1px solid #2e7a58 !important;
            border-radius: 16px !important;
            color: #ffffff !important;
            box-shadow: none !important;
        }

        section[data-testid="stSidebar"] div[data-baseweb="select"] span {
            color: #ffffff !important;
            font-weight: 600 !important;
        }

        section[data-testid="stSidebar"] div[data-baseweb="select"] svg {
            fill: #dff7e7 !important;
            color: #dff7e7 !important;
        }

        section[data-testid="stSidebar"] .stSlider [data-testid="stThumbValue"] {
            color: white !important;
        }

        section[data-testid="stSidebar"] .stSlider div[role="slider"] {
            background-color: #ffffff !important;
            border: 2px solid #2d9b63 !important;
        }

        section[data-testid="stSidebar"] .stSlider [data-testid="stTickBarMin"] {
            background: #dff7e7 !important;
        }

        section[data-testid="stSidebar"] .stSlider [data-testid="stTickBarMax"] {
            background: rgba(255,255,255,0.18) !important;
        }

        .hero {
            background: linear-gradient(135deg, #17553b 0%, #1f7a4d 54%, #2d9b63 100%);
            border-radius: 30px;
            padding: 38px 38px 34px 38px;
            margin-bottom: 24px;
            box-shadow: 0 20px 42px rgba(18, 59, 43, 0.16);
        }

        .hero-grid {
            display: grid;
            grid-template-columns: 1.35fr 0.9fr;
            gap: 24px;
            align-items: stretch;
        }

        .eyebrow {
            display: inline-flex;
            align-items: center;
            padding: 9px 14px;
            border-radius: 999px;
            background: rgba(255,255,255,0.12);
            border: 1px solid rgba(255,255,255,0.14);
            color: #ffffff !important;
            font-size: 0.82rem;
            font-weight: 700;
            margin-bottom: 16px;
        }

        .hero h1 {
            color: #ffffff !important;
            font-size: clamp(2.25rem, 2.05rem + 1vw, 3.3rem);
            line-height: 1.18;
            margin: 0 0 0.85rem 0;
            font-weight: 800;
            letter-spacing: -0.03em;
            overflow-wrap: anywhere;
        }

        .hero p {
            color: rgba(255,255,255,0.93) !important;
            font-size: 1.02rem;
            line-height: 1.8;
            margin: 0;
            max-width: 860px;
        }

        .hero-side {
            background: rgba(255,255,255,0.10);
            border: 1px solid rgba(255,255,255,0.12);
            border-radius: 24px;
            padding: 22px;
            backdrop-filter: blur(6px);
        }

        .hero-side h3 {
            color: #ffffff !important;
            margin: 0 0 12px 0;
            font-size: 1.08rem;
            font-weight: 800;
        }

        .hero-side ul {
            margin: 0;
            padding-left: 18px;
        }

        .hero-side li {
            color: rgba(255,255,255,0.94) !important;
            margin-bottom: 10px;
            line-height: 1.6;
        }

        .chip-row {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 18px;
        }

        .chip {
            background: rgba(255,255,255,0.12);
            color: #ffffff !important;
            border: 1px solid rgba(255,255,255,0.16);
            border-radius: 999px;
            padding: 9px 13px;
            font-size: 0.84rem;
            font-weight: 700;
        }

        .kpi-card {
            min-height: 168px;
            background: linear-gradient(180deg, #ffffff 0%, #f7fbf8 100%);
            border: 1px solid var(--line);
            border-radius: 24px;
            padding: 22px 20px 18px 20px;
            box-shadow: var(--shadow);
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }

        .kpi-label {
            color: #597366;
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            font-weight: 800;
            margin-bottom: 10px;
        }

        .kpi-value {
            color: #10281e;
            font-size: 2rem;
            line-height: 1.08;
            font-weight: 800;
            margin-bottom: 10px;
            min-height: 42px;
            display: flex;
            align-items: center;
        }

        .kpi-note {
            color: #5a7367;
            font-size: 0.94rem;
            line-height: 1.55;
            min-height: 44px;
        }

        .panel {
            background: linear-gradient(180deg, #ffffff 0%, #fbfdfb 100%);
            border: 1px solid var(--line);
            border-radius: 26px;
            padding: 24px;
            margin-bottom: 18px;
            box-shadow: var(--shadow);
        }

        .panel-title {
            color: #10281e !important;
            font-size: 1.1rem;
            font-weight: 800;
            margin-bottom: 14px;
            letter-spacing: -0.01em;
        }

        .soft-box,
        .success-box,
        .warning-box,
        .info-box {
            border-radius: 18px;
            padding: 16px 18px;
            margin-top: 14px;
            line-height: 1.7;
            border: 1px solid transparent;
        }

        .soft-box {
            background: #f3fbf6;
            border-color: #d8eadf;
            color: #123b2b !important;
        }

        .success-box {
            background: var(--success-bg);
            border-color: #d2e6d9;
            color: #164b35 !important;
        }

        .info-box {
            background: var(--info-bg);
            border-color: #d5e8db;
            color: #164b35 !important;
        }

        .warning-box {
            background: var(--warn-bg);
            border-color: #edd8ab;
            color: #8a5a00 !important;
        }

        .stTabs [data-baseweb="tab-border"] {
            display: none !important;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 12px;
            margin-top: 18px !important;
            margin-bottom: 20px !important;
            padding-top: 6px;
        }

        .stTabs [data-baseweb="tab"] {
            background: #eef7f0;
            color: #18422f !important;
            border-radius: 999px;
            padding: 12px 20px;
            border: 1px solid #d7e7dc;
            font-weight: 700;
            min-height: 48px;
        }

        .stTabs [data-baseweb="tab"] * {
            color: #18422f !important;
        }

        .stTabs [aria-selected="true"] {
            background: #1f7a4d !important;
            color: #ffffff !important;
            border-color: #1f7a4d !important;
        }

        .stTabs [aria-selected="true"] * {
            color: #ffffff !important;
        }

        .stDataFrame, .dataframe {
            border-radius: 22px !important;
            overflow: hidden !important;
            border: 1px solid #d8e6dd !important;
        }

        .stDataFrame [data-testid="stDataFrameResizable"] {
            border-radius: 22px !important;
        }

        div[data-testid="stMetric"] {
            min-height: 116px;
        }

        div[data-testid="metric-container"] {
            background: linear-gradient(180deg, #ffffff 0%, #f7fbf8 100%);
            border: 1px solid var(--line);
            border-radius: 18px;
            padding: 14px 16px;
        }

        div[data-testid="metric-container"] * {
            color: #10281e !important;
        }

        .stMarkdown p,
        .stMarkdown li,
        .stCaption,
        .stText,
        p, li, span {
            color: #10281e;
        }

        .stDownloadButton > button,
        .stButton > button {
            background: linear-gradient(135deg, #1b6b43 0%, #28945e 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 16px !important;
            padding: 0.78rem 1.35rem !important;
            font-weight: 800 !important;
            box-shadow: 0 12px 26px rgba(31, 122, 77, 0.18) !important;
        }

        .stDownloadButton > button:hover,
        .stButton > button:hover {
            background: linear-gradient(135deg, #145235 0%, #1f7a4d 100%) !important;
        }

        .footer-note {
            color: #5a7367;
            font-size: 0.93rem;
            margin-top: 8px;
            padding-bottom: 6px;
        }

        @media (max-width: 1100px) {
            .hero-grid {
                grid-template-columns: 1fr;
            }
            .hero {
                padding: 30px 24px 28px 24px;
            }
        }

        @media (max-width: 640px) {
            .block-container {
                padding-left: 1rem;
                padding-right: 1rem;
            }
            .hero {
                padding: 24px 18px;
                border-radius: 24px;
            }
            .panel, .kpi-card {
                border-radius: 20px;
                padding: 18px;
            }
            .hero h1 {
                font-size: 1.95rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def calculate_costs(compute_hours, storage_gb, transfer_gb):
    rows = []
    for provider, rates in PROVIDERS.items():
        compute_cost = compute_hours * rates["compute"]
        storage_cost = storage_gb * rates["storage"]
        transfer_cost = transfer_gb * rates["transfer"]
        total = compute_cost + storage_cost + transfer_cost

        rows.append(
            {
                "Provider": provider,
                "Compute Cost ($)": round(compute_cost, 2),
                "Storage Cost ($)": round(storage_cost, 2),
                "Data Transfer Cost ($)": round(transfer_cost, 2),
                "Total Monthly Cost ($)": round(total, 2),
                "Scalability Score": rates["scalability"],
                "Performance Score": rates["performance"],
                "Uptime (%)": rates["uptime"],
                "Key Strength": rates["strength"],
            }
        )
    return pd.DataFrame(rows).sort_values("Total Monthly Cost ($)").reset_index(drop=True)


def sustainability_analysis(tokens_m, optimized_pct, model_efficiency):
    baseline_kwh = tokens_m * 0.55
    adjusted_kwh = baseline_kwh * (1 - optimized_pct / 100) * model_efficiency
    saved_kwh = max(0, baseline_kwh - adjusted_kwh)

    token_waste_score = max(0, 100 - optimized_pct * 1.1)
    model_score = max(0, 100 - ((model_efficiency - 0.65) / 0.35) * 35)
    sustainability_score = round((token_waste_score * 0.55) + (model_score * 0.45))
    sustainability_score = max(0, min(100, sustainability_score))

    return round(baseline_kwh, 2), round(adjusted_kwh, 2), round(saved_kwh, 2), sustainability_score


def get_recommendations(df, sustainability_score):
    cheapest = df.iloc[0]["Provider"]
    scalable = df.sort_values("Scalability Score", ascending=False).iloc[0]["Provider"]
    performant = df.sort_values("Performance Score", ascending=False).iloc[0]["Provider"]

    if sustainability_score >= 80:
        sustainability_text = (
            "Your AI workload is relatively efficient. Focus on response length control, caching, "
            "and routing smaller tasks to lighter models."
        )
        box_class = "success-box"
    elif sustainability_score >= 60:
        sustainability_text = (
            "Your setup is acceptable, but there is still meaningful scope for optimization through "
            "prompt trimming, batching, and retrieval-based context control."
        )
        box_class = "info-box"
    else:
        sustainability_text = (
            "Your token and model strategy likely wastes energy. Reduce repetitive context, enforce "
            "token limits, and shift routine inference to smaller or specialized models."
        )
        box_class = "warning-box"

    return cheapest, scalable, performant, sustainability_text, box_class


def create_cost_chart(df):
    fig, ax = plt.subplots(figsize=(8.6, 4.8))
    colors = ["#1f7a4d", "#2d9b63", "#8ec5a3"]
    bars = ax.bar(df["Provider"], df["Total Monthly Cost ($)"], color=colors[:len(df)], width=0.56)

    for bar in bars:
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            height + 4,
            f"${height:.2f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            color="#10281e"
        )

    ax.set_title("Monthly Cloud Cost Comparison", fontsize=14, fontweight="bold", color="#10281e", pad=12)
    ax.set_ylabel("Cost in USD", color="#567164", fontsize=11)
    ax.tick_params(axis="x", colors="#4f6a5e", labelsize=10)
    ax.tick_params(axis="y", colors="#4f6a5e", labelsize=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#d5e3da")
    ax.spines["bottom"].set_color("#d5e3da")
    ax.grid(axis="y", linestyle="--", linewidth=0.8, alpha=0.22)
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#ffffff")
    plt.tight_layout()
    return fig


def create_score_chart(df):
    fig, ax = plt.subplots(figsize=(8.6, 4.8))
    x = list(range(len(df)))

    ax.plot(
        x,
        df["Scalability Score"],
        marker="o",
        markersize=8,
        linewidth=3,
        color="#1f7a4d",
        label="Scalability"
    )
    ax.plot(
        x,
        df["Performance Score"],
        marker="o",
        markersize=8,
        linewidth=3,
        color="#2d9b63",
        label="Performance"
    )

    ax.fill_between(x, df["Scalability Score"], color="#1f7a4d", alpha=0.06)
    ax.fill_between(x, df["Performance Score"], color="#2d9b63", alpha=0.05)

    ax.set_xticks(x, df["Provider"])
    ax.set_ylim(8.4, 9.8)
    ax.set_title("Scalability and Performance Profile", fontsize=14, fontweight="bold", color="#10281e", pad=12)
    ax.tick_params(axis="x", colors="#4f6a5e", labelsize=10)
    ax.tick_params(axis="y", colors="#4f6a5e", labelsize=10)
    ax.grid(True, linestyle="--", linewidth=0.8, alpha=0.20)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#d5e3da")
    ax.spines["bottom"].set_color("#d5e3da")
    ax.legend(frameon=False, loc="upper left")
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#ffffff")
    plt.tight_layout()
    return fig


def clean_text(text):
    replacements = {
        "•": "-",
        "–": "-",
        "—": "-",
        "₹": "Rs.",
        "→": "to",
        "✓": "OK",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


def safe_multicell(pdf, text, h=7):
    text = clean_text(str(text)).strip()
    if not text:
        return
    available_width = pdf.w - pdf.l_margin - pdf.r_margin
    safe_width = max(available_width - 2, 60)
    pdf.multi_cell(safe_width, h, text)
    pdf.ln(0.5)


def build_pdf(
    workload,
    region,
    compute_hours,
    storage_gb,
    transfer_gb,
    tokens_m,
    optimized_pct,
    model_efficiency,
    df,
    baseline_kwh,
    adjusted_kwh,
    saved_kwh,
    sustainability_score,
):
    cheapest, scalable, performant, sustainability_text, _ = get_recommendations(df, sustainability_score)

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_margins(12, 12, 12)
    pdf.set_font("Helvetica", "", 11)

    pdf.set_fill_color(31, 122, 77)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 12, "CloudCost GreenOps Report", ln=True, fill=True)

    pdf.ln(4)
    pdf.set_text_color(16, 40, 30)
    pdf.set_font("Helvetica", "", 11)
    safe_multicell(pdf, f"Generated on: {datetime.now().strftime('%d %b %Y, %H:%M')}")

    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 9, "1. Workload Summary", ln=True)

    pdf.set_font("Helvetica", "", 11)
    summary_lines = [
        f"Workload type: {workload}",
        f"Region: {region}",
        f"Compute hours per month: {compute_hours}",
        f"Storage per month: {storage_gb} GB",
        f"Data transfer per month: {transfer_gb} GB",
        f"AI token volume per month: {tokens_m} million tokens",
        f"Token optimization target: {optimized_pct}%",
        f"Model efficiency factor: {model_efficiency}",
    ]
    for line in summary_lines:
        safe_multicell(pdf, line)

    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 9, "2. Cloud Cost Comparison", ln=True)
    pdf.set_font("Helvetica", "", 11)

    for _, row in df.iterrows():
        line = (
            f"{row['Provider']}: Total ${row['Total Monthly Cost ($)']}, "
            f"Compute ${row['Compute Cost ($)']}, "
            f"Storage ${row['Storage Cost ($)']}, "
            f"Transfer ${row['Data Transfer Cost ($)']}, "
            f"Scalability {row['Scalability Score']}, "
            f"Performance {row['Performance Score']}, "
            f"Uptime {row['Uptime (%)']}%."
        )
        safe_multicell(pdf, line)

    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 9, "3. Sustainable AI Analysis", ln=True)
    pdf.set_font("Helvetica", "", 11)

    ai_lines = [
        f"Baseline energy estimate: {baseline_kwh} kWh per month",
        f"Optimized energy estimate: {adjusted_kwh} kWh per month",
        f"Estimated energy savings: {saved_kwh} kWh per month",
        f"Sustainability score: {sustainability_score}/100",
    ]
    for line in ai_lines:
        safe_multicell(pdf, line)

    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 9, "4. Final Recommendations", ln=True)
    pdf.set_font("Helvetica", "", 11)

    recommendations = [
        f"Lowest estimated cost provider: {cheapest}",
        f"Best scalability provider: {scalable}",
        f"Best performance provider: {performant}",
        sustainability_text,
        "Optimization actions: use caching, smaller task-specific models, prompt trimming, response length limits, batching, and retrieval-based context injection.",
    ]
    for item in recommendations:
        safe_multicell(pdf, f"- {item}")

    pdf.ln(2)
    pdf.set_font("Helvetica", "I", 10)
    pdf.set_text_color(86, 113, 100)
    safe_multicell(
        pdf,
        "This report is generated for academic project demonstration and uses sample cost assumptions for comparative analysis."
    )

    return bytes(pdf.output(dest="S"))


inject_professional_css()

st.markdown(
    """
    <div class="hero">
        <div class="hero-grid">
            <div>
                <div class="eyebrow">Cloud Sustainability • Cost Intelligence • Green AI</div>
                <h1>CloudCost GreenOps Dashboard</h1>
                <p>
                    A professional decision-support dashboard for comparing cloud infrastructure cost,
                    evaluating platform scalability and performance, and estimating AI token-related
                    energy efficiency for sustainable computing projects.
                </p>
                <div class="chip-row">
                    <div class="chip">Compute, storage, transfer analysis</div>
                    <div class="chip">AWS vs Azure vs GCP</div>
                    <div class="chip">Sustainable token strategy</div>
                    <div class="chip">PDF export for submission</div>
                </div>
            </div>
            <div class="hero-side">
                <h3>What this dashboard delivers</h3>
                <ul>
                    <li>Live monthly cost calculation for realistic application workloads</li>
                    <li>Cloud provider comparison across pricing, scalability, and performance</li>
                    <li>Green AI analysis based on token volume and optimization behavior</li>
                    <li>Submission-ready downloadable PDF summary report</li>
                </ul>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("## Dashboard Controls")
    workload = st.selectbox("Select workload preset", list(WORKLOADS.keys()))
    preset = WORKLOADS[workload]

    region = st.selectbox("Deployment region", ["US East", "Europe West", "Asia South", "India Central"])
    compute_hours = st.slider("Compute hours per month", 100, 2000, preset["compute_hours"], step=10)
    storage_gb = st.slider("Storage per month (GB)", 50, 5000, preset["storage_gb"], step=50)
    transfer_gb = st.slider("Data transfer per month (GB)", 50, 10000, preset["transfer_gb"], step=50)

    st.markdown("---")

    tokens_m = st.slider("AI tokens per month (million)", 10, 1000, preset["monthly_tokens_m"], step=10)
    optimized_pct = st.slider("Token optimization target (%)", 0, 60, 20, step=5)
    model_efficiency = st.select_slider(
        "Model efficiency factor",
        options=[0.65, 0.75, 0.85, 0.95, 1.00],
        value=0.85
    )
    st.caption("Lower factor means more efficient model selection and inference behavior.")

cost_df = calculate_costs(compute_hours, storage_gb, transfer_gb)
baseline_kwh, adjusted_kwh, saved_kwh, sustainability_score = sustainability_analysis(
    tokens_m, optimized_pct, model_efficiency
)
cheapest, scalable, performant, sustainability_text, box_class = get_recommendations(
    cost_df, sustainability_score
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div>
                <div class="kpi-label">Lowest Monthly Cost</div>
                <div class="kpi-value">${cost_df.iloc[0]["Total Monthly Cost ($)"]}</div>
            </div>
            <div class="kpi-note">{cheapest} is the most economical option for this workload.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c2:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div>
                <div class="kpi-label">Best Scalability</div>
                <div class="kpi-value">{scalable}</div>
            </div>
            <div class="kpi-note">Highest scalability score: {cost_df["Scalability Score"].max()}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c3:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div>
                <div class="kpi-label">Potential Energy Saved</div>
                <div class="kpi-value">{saved_kwh} kWh</div>
            </div>
            <div class="kpi-note">Estimated monthly savings with optimization settings.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c4:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div>
                <div class="kpi-label">Sustainability Score</div>
                <div class="kpi-value">{sustainability_score}/100</div>
            </div>
            <div class="kpi-note">Higher score indicates more energy-aware AI usage.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

tab1, tab2, tab3, tab4 = st.tabs(
    ["Cost Calculator", "Cloud Comparison", "Green AI", "Download Report"]
)

with tab1:
    left, right = st.columns([1.18, 0.82])

    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Monthly cost breakdown by provider</div>', unsafe_allow_html=True)

        cost_table = cost_df[
            ["Provider", "Compute Cost ($)", "Storage Cost ($)", "Data Transfer Cost ($)", "Total Monthly Cost ($)"]
        ].copy()

        st.dataframe(
            cost_table.style.format({
                "Compute Cost ($)": "${:.2f}",
                "Storage Cost ($)": "${:.2f}",
                "Data Transfer Cost ($)": "${:.2f}",
                "Total Monthly Cost ($)": "${:.2f}",
            }),
            use_container_width=True,
            hide_index=True,
            height=230
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Executive decision summary</div>', unsafe_allow_html=True)
        st.write(
            f"For the selected **{workload}** workload in **{region}**, **{cheapest}** currently delivers "
            f"the lowest estimated monthly cost under the configured compute, storage, and transfer assumptions."
        )
        st.write(
            f"This workload profile uses **{compute_hours} compute hours**, **{storage_gb} GB storage**, "
            f"and **{transfer_gb} GB outbound transfer** each month."
        )
        st.markdown(
            f'<div class="{box_class}"><strong>AI sustainability insight:</strong><br>{sustainability_text}</div>',
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">Visual cost comparison</div>', unsafe_allow_html=True)
    st.pyplot(create_cost_chart(cost_df), clear_figure=True, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    left, right = st.columns([1, 1])

    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Provider scorecard</div>', unsafe_allow_html=True)

        provider_table = cost_df[
            ["Provider", "Total Monthly Cost ($)", "Scalability Score", "Performance Score", "Uptime (%)", "Key Strength"]
        ].copy()

        st.dataframe(
            provider_table.style.format({
                "Total Monthly Cost ($)": "${:.2f}",
                "Scalability Score": "{:.1f}",
                "Performance Score": "{:.1f}",
                "Uptime (%)": "{:.2f}",
            }),
            use_container_width=True,
            hide_index=True,
            height=230
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Cloud cost software landscape</div>', unsafe_allow_html=True)
        tools_df = pd.DataFrame(
            SOFTWARE_TOOLS,
            columns=["Software", "Pricing", "Core Strength", "Scalability", "Performance"]
        )
        st.dataframe(tools_df, use_container_width=True, hide_index=True, height=230)
        st.markdown(
            """
            <div class="soft-box">
                These tools are useful reference examples for the cloud cost software comparison section of your project.
                They support the discussion around visibility, governance, optimization, and operational scalability.
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">Scalability vs performance trends</div>', unsafe_allow_html=True)
    st.pyplot(create_score_chart(cost_df), clear_figure=True, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with tab3:
    left, right = st.columns([0.92, 1.08])

    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Energy estimation model</div>', unsafe_allow_html=True)
        st.metric("Baseline energy", f"{baseline_kwh} kWh/month")
        st.metric("Optimized energy", f"{adjusted_kwh} kWh/month")
        st.metric("Potential savings", f"{saved_kwh} kWh/month")
        st.metric("Optimization target", f"{optimized_pct}%")
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Recommended green AI actions</div>', unsafe_allow_html=True)
        st.markdown("- Use smaller task-specific models for routine queries.")
        st.markdown("- Trim prompts and remove repeated context wherever possible.")
        st.markdown("- Cache repeated outputs and embeddings for common requests.")
        st.markdown("- Batch similar inference jobs to improve utilization efficiency.")
        st.markdown("- Use retrieval-based context instead of sending full documents every time.")
        st.markdown("- Limit response length and unnecessary retries.")
        st.markdown(
            f'<div class="{box_class}"><strong>Sustainability status:</strong><br>{sustainability_text}</div>',
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">Sustainability progress indicator</div>', unsafe_allow_html=True)
    st.progress(min(sustainability_score, 100) / 100)
    st.caption("A higher score indicates better token efficiency and stronger energy-aware model choices.")
    st.markdown("</div>", unsafe_allow_html=True)

with tab4:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">Export PDF report</div>', unsafe_allow_html=True)
    st.write(
        "Generate a polished PDF containing workload inputs, cloud cost comparison, "
        "sustainability analysis, and final recommendations for project submission or presentation."
    )

    pdf_bytes = build_pdf(
        workload,
        region,
        compute_hours,
        storage_gb,
        transfer_gb,
        tokens_m,
        optimized_pct,
        model_efficiency,
        cost_df,
        baseline_kwh,
        adjusted_kwh,
        saved_kwh,
        sustainability_score,
    )

    st.download_button(
        label="Download Report (PDF)",
        data=pdf_bytes,
        file_name="cloudcost_greenops_report.pdf",
        mime="application/pdf",
    )

    st.markdown(
        """
        <div class="success-box">
            The exported report summarizes cost estimation, cloud comparison, sustainable AI analysis,
            and final recommendations in a clean submission-ready structure.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown(
    """
    <div class="footer-note">
        Professional academic dashboard for efficient computing, cloud cost evaluation, and AI sustainability analysis.
    </div>
    """,
    unsafe_allow_html=True,
)