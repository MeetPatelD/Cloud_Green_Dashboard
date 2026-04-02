from io import BytesIO
from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from fpdf import FPDF


st.set_page_config(
    page_title="CloudCost GreenOps Dashboard",
    page_icon="☁️",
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
            --bg: #f4f7fb;
            --panel: #ffffff;
            --panel-2: #f8fafc;
            --text: #0f172a;
            --muted: #475569;
            --line: #dbe3ee;
            --primary: #0f766e;
            --primary-2: #0b5d57;
            --accent: #2563eb;
            --success: #15803d;
            --warning: #b45309;
            --danger: #b91c1c;
            --shadow: 0 12px 30px rgba(15, 23, 42, 0.08);
        }

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        .stApp {
            background:
                radial-gradient(circle at top right, rgba(37, 99, 235, 0.08), transparent 22%),
                radial-gradient(circle at left top, rgba(15, 118, 110, 0.08), transparent 28%),
                linear-gradient(180deg, #f8fbff 0%, #f4f7fb 100%);
            color: var(--text);
        }

        .block-container {
            max-width: 1380px;
            padding-top: 1.2rem;
            padding-bottom: 2rem;
        }

        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0f172a 0%, #111827 100%);
            border-right: 1px solid rgba(255,255,255,0.07);
        }

        section[data-testid="stSidebar"] * {
            color: #e5eefc !important;
        }

        section[data-testid="stSidebar"] .stSlider label,
        section[data-testid="stSidebar"] .stSelectbox label,
        section[data-testid="stSidebar"] .stMarkdown,
        section[data-testid="stSidebar"] .stCaption {
            color: #d7e3f5 !important;
        }

        div[data-baseweb="select"] > div,
        div[data-baseweb="input"] > div {
            background: #ffffff !important;
            color: #0f172a !important;
            border: 1px solid #dbe3ee !important;
        }

        .stSlider [data-testid="stTickBarMin"],
        .stSlider [data-testid="stTickBarMax"] {
            background: rgba(148, 163, 184, 0.25) !important;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 10px;
            margin-bottom: 10px;
        }

        .stTabs [data-baseweb="tab"] {
            background: #eaf0f7;
            color: #1e293b;
            border-radius: 999px;
            padding: 10px 18px;
            font-weight: 600;
            border: 1px solid #d7e2ef;
        }

        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #0f766e 0%, #0b5d57 100%);
            color: #ffffff !important;
            border-color: transparent;
        }

        .hero {
            background: linear-gradient(135deg, rgba(15,118,110,0.08), rgba(37,99,235,0.08)), #ffffff;
            border: 1px solid var(--line);
            border-radius: 28px;
            padding: 34px 34px 28px 34px;
            box-shadow: var(--shadow);
            margin-bottom: 18px;
        }

        .hero-grid {
            display: grid;
            grid-template-columns: 1.3fr 0.9fr;
            gap: 18px;
            align-items: center;
        }

        .eyebrow {
            display: inline-block;
            padding: 8px 12px;
            border-radius: 999px;
            background: #ecfeff;
            color: #0f766e;
            font-size: 0.82rem;
            font-weight: 700;
            letter-spacing: 0.02em;
            border: 1px solid rgba(15,118,110,0.14);
            margin-bottom: 14px;
        }

        .hero h1 {
            color: #0f172a !important;
            font-size: 2.65rem;
            line-height: 1.08;
            margin-bottom: 0.65rem;
            font-weight: 800;
            letter-spacing: -0.03em;
        }

        .hero p {
            color: #475569 !important;
            font-size: 1rem;
            line-height: 1.75;
            max-width: 820px;
            margin-bottom: 0.85rem;
        }

        .hero-side {
            background: linear-gradient(180deg, #0f172a 0%, #172554 100%);
            border-radius: 24px;
            padding: 22px;
            color: #f8fafc !important;
            box-shadow: inset 0 1px 0 rgba(255,255,255,0.06);
        }

        .hero-side h3, .hero-side p, .hero-side li, .hero-side div {
            color: #f8fafc !important;
        }

        .hero-list {
            margin: 0;
            padding-left: 18px;
        }

        .hero-list li {
            margin-bottom: 8px;
            color: #dbeafe !important;
            line-height: 1.5;
        }

        .stat-card {
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: 22px;
            padding: 18px 20px;
            box-shadow: var(--shadow);
        }

        .stat-label {
            color: #64748b;
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            font-weight: 700;
            margin-bottom: 6px;
        }

        .stat-value {
            color: #0f172a;
            font-size: 1.9rem;
            font-weight: 800;
            margin-bottom: 4px;
        }

        .stat-note {
            color: #475569;
            font-size: 0.92rem;
        }

        .panel {
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: 24px;
            padding: 22px;
            box-shadow: var(--shadow);
            margin-bottom: 16px;
        }

        .panel-title {
            color: #0f172a !important;
            font-size: 1.08rem;
            font-weight: 750;
            margin-bottom: 12px;
        }

        .info-box,
        .success-box,
        .warning-box {
            border-radius: 18px;
            padding: 16px 18px;
            margin-top: 12px;
            line-height: 1.65;
            border: 1px solid transparent;
        }

        .info-box {
            background: #eff6ff;
            border-color: rgba(37, 99, 235, 0.14);
            color: #1e3a8a !important;
        }

        .success-box {
            background: #f0fdf4;
            border-color: rgba(21, 128, 61, 0.14);
            color: #166534 !important;
        }

        .warning-box {
            background: #fff7ed;
            border-color: rgba(180, 83, 9, 0.14);
            color: #9a3412 !important;
        }

        .mini-chip-wrap {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 14px;
        }

        .mini-chip {
            background: #ffffff;
            color: #0f172a;
            border: 1px solid #dbe3ee;
            border-radius: 999px;
            padding: 8px 12px;
            font-size: 0.85rem;
            font-weight: 600;
        }

        div[data-testid="metric-container"] {
            background: #ffffff;
            border: 1px solid var(--line);
            padding: 14px 16px;
            border-radius: 18px;
            box-shadow: var(--shadow);
        }

        div[data-testid="metric-container"] label,
        div[data-testid="metric-container"] div {
            color: #0f172a !important;
        }

        .dataframe, .stDataFrame {
            border-radius: 18px !important;
            overflow: hidden !important;
        }

        .stDownloadButton > button,
        .stButton > button {
            background: linear-gradient(135deg, #0f766e 0%, #0b5d57 100%) !important;
            color: white !important;
            border: none !important;
            border-radius: 14px !important;
            padding: 0.7rem 1.2rem !important;
            font-weight: 700 !important;
            box-shadow: 0 10px 24px rgba(15,118,110,0.18) !important;
        }

        .stDownloadButton > button:hover,
        .stButton > button:hover {
            background: linear-gradient(135deg, #0b5d57 0%, #094b47 100%) !important;
        }

        .footer-note {
            color: #475569;
            font-size: 0.92rem;
            margin-top: 8px;
        }

        @media (max-width: 980px) {
            .hero-grid {
                grid-template-columns: 1fr;
            }
            .hero h1 {
                font-size: 2rem;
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

    df = pd.DataFrame(rows).sort_values("Total Monthly Cost ($)").reset_index(drop=True)
    return df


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
            "and routing small tasks to lighter models."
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
    fig, ax = plt.subplots(figsize=(8, 4.5))
    colors = ["#0f766e", "#2563eb", "#94a3b8"]
    bars = ax.bar(df["Provider"], df["Total Monthly Cost ($)"], color=colors[: len(df)], width=0.55)

    for bar in bars:
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            height + 5,
            f"${height:.2f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            color="#0f172a"
        )

    ax.set_title("Monthly cloud cost comparison", fontsize=14, fontweight="bold", color="#0f172a")
    ax.set_ylabel("Cost in USD", color="#334155")
    ax.tick_params(axis="x", colors="#334155")
    ax.tick_params(axis="y", colors="#334155")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#cbd5e1")
    ax.spines["bottom"].set_color("#cbd5e1")
    ax.grid(axis="y", linestyle="--", alpha=0.25)
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#ffffff")
    plt.tight_layout()
    return fig


def create_score_chart(df):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    x = list(range(len(df)))

    ax.plot(
        x,
        df["Scalability Score"],
        marker="o",
        markersize=8,
        linewidth=2.8,
        color="#0f766e",
        label="Scalability"
    )
    ax.plot(
        x,
        df["Performance Score"],
        marker="o",
        markersize=8,
        linewidth=2.8,
        color="#2563eb",
        label="Performance"
    )

    ax.set_xticks(x, df["Provider"])
    ax.set_ylim(8.4, 9.8)
    ax.set_title("Scalability and performance profile", fontsize=14, fontweight="bold", color="#0f172a")
    ax.tick_params(axis="x", colors="#334155")
    ax.tick_params(axis="y", colors="#334155")
    ax.grid(True, linestyle="--", alpha=0.25)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#cbd5e1")
    ax.spines["bottom"].set_color("#cbd5e1")
    ax.legend(frameon=False)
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

    pdf.set_fill_color(15, 118, 110)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 12, "CloudCost GreenOps Report", ln=True, fill=True)

    pdf.ln(4)
    pdf.set_text_color(30, 41, 59)
    pdf.set_font("Helvetica", "", 11)
    safe_multicell(pdf, f"Generated on: {datetime.now().strftime('%d %b %Y, %H:%M')}")

    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(15, 23, 42)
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
    pdf.set_text_color(71, 85, 105)
    safe_multicell(
        pdf,
        "This report is generated for academic project demonstration and uses sample cost assumptions for comparative analysis."
    )

    pdf_bytes = bytes(pdf.output(dest="S"))
    return pdf_bytes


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
                <div class="mini-chip-wrap">
                    <div class="mini-chip">Compute, storage, transfer analysis</div>
                    <div class="mini-chip">AWS vs Azure vs GCP</div>
                    <div class="mini-chip">Sustainable token strategy</div>
                    <div class="mini-chip">PDF export for submission</div>
                </div>
            </div>
            <div class="hero-side">
                <h3 style="margin-top:0; margin-bottom:10px;">What this dashboard delivers</h3>
                <ul class="hero-list">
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
        <div class="stat-card">
            <div class="stat-label">Lowest Monthly Cost</div>
            <div class="stat-value">${cost_df.iloc[0]["Total Monthly Cost ($)"]}</div>
            <div class="stat-note">{cheapest} is the most economical option for this workload.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c2:
    st.markdown(
        f"""
        <div class="stat-card">
            <div class="stat-label">Best Scalability</div>
            <div class="stat-value">{scalable}</div>
            <div class="stat-note">Highest scalability score: {cost_df["Scalability Score"].max()}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c3:
    st.markdown(
        f"""
        <div class="stat-card">
            <div class="stat-label">Potential Energy Saved</div>
            <div class="stat-value">{saved_kwh} kWh</div>
            <div class="stat-note">Estimated monthly savings with optimization settings.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c4:
    st.markdown(
        f"""
        <div class="stat-card">
            <div class="stat-label">Sustainability Score</div>
            <div class="stat-value">{sustainability_score}/100</div>
            <div class="stat-note">Higher score indicates more energy-aware AI usage.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

tab1, tab2, tab3, tab4 = st.tabs(
    ["Cost Calculator", "Cloud Comparison", "Green AI", "Download Report"]
)

with tab1:
    left, right = st.columns([1.2, 0.8])

    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Monthly cost breakdown by provider</div>', unsafe_allow_html=True)
        st.dataframe(
            cost_df[
                [
                    "Provider",
                    "Compute Cost ($)",
                    "Storage Cost ($)",
                    "Data Transfer Cost ($)",
                    "Total Monthly Cost ($)",
                ]
            ],
            use_container_width=True,
            hide_index=True,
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
        st.dataframe(
            cost_df[
                [
                    "Provider",
                    "Total Monthly Cost ($)",
                    "Scalability Score",
                    "Performance Score",
                    "Uptime (%)",
                    "Key Strength",
                ]
            ],
            use_container_width=True,
            hide_index=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Cloud cost software landscape</div>', unsafe_allow_html=True)
        tools_df = pd.DataFrame(
            SOFTWARE_TOOLS,
            columns=["Software", "Pricing", "Core Strength", "Scalability", "Performance"]
        )
        st.dataframe(tools_df, use_container_width=True, hide_index=True)
        st.markdown(
            """
            <div class="info-box">
                These tools are useful reference examples for the project section on cloud cost software comparison.
                They strengthen the academic explanation of pricing visibility, governance, and optimization capability.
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
    left, right = st.columns([0.9, 1.1])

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
        "sustainability analysis, and final recommendations for project submission or viva presentation."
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
            The exported report is optimized for direct academic use and summarizes cost, cloud comparison,
            sustainable AI analysis, and final recommendations in a clean structure.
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