from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
PLOTS = ROOT / "outputs" / "plots"
REPORTS = ROOT / "outputs" / "reports"


def run_analysis():
    for folder in (PROCESSED, PLOTS, REPORTS):
        folder.mkdir(parents=True, exist_ok=True)

    # 1. National e-waste analysis
    national = pd.read_csv(RAW / "india_national_ewaste_trends.csv")

    national["recycling_share_percent"] = (
        national["ewaste_recycled_mt"]
        / national["ewaste_generated_mt"] * 100
    )

    national.to_csv(
        PROCESSED / "national_ewaste_analysis.csv", index=False
    )

    # Chart 1: National generation and recycling
    plt.figure(figsize=(10, 5))
    plt.plot(
        national["financial_year"],
        national["ewaste_generated_mt"] / 1000,
        marker="o",
        label="Estimated e-waste generated"
    )
    plt.plot(
        national["financial_year"],
        national["ewaste_recycled_mt"] / 1000,
        marker="o",
        label="E-waste recycled"
    )
    plt.title("India: E-waste Generation and Recycling")
    plt.xlabel("Financial year")
    plt.ylabel("Thousand metric tonnes")
    plt.xticks(rotation=30)
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        PLOTS / "india_ewaste_generation_vs_recycling.png", dpi=200
    )
    plt.close()

    # Chart 2: National recycling share
    plt.figure(figsize=(9, 5))
    plt.bar(
        national["financial_year"],
        national["recycling_share_percent"]
    )
    plt.title("Reported Recycling as a Share of Estimated E-waste Generation")
    plt.xlabel("Financial year")
    plt.ylabel("Percent")
    plt.xticks(rotation=30)
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(PLOTS / "national_recycling_share.png", dpi=200)
    plt.close()

    # 2. State-wise recycling analysis
    state = pd.read_csv(RAW / "statewise_ewaste_recycling.csv")

    state.to_csv(
        PROCESSED / "statewise_ewaste_recycling_cleaned.csv",
        index=False
    )

    latest = state.dropna(
        subset=["recycled_2024_25_mt"]
    ).sort_values("recycled_2024_25_mt", ascending=False)

    plt.figure(figsize=(11, 7))
    plt.barh(
        latest["state"][::-1],
        latest["recycled_2024_25_mt"][::-1]
    )
    plt.title(
        "State-wise E-waste Processed by Registered Recyclers (FY 2024-25)"
    )
    plt.xlabel("Metric tonnes")
    plt.ylabel("State")
    plt.tight_layout()
    plt.savefig(
        PLOTS / "statewise_ewaste_processed_2024_25.png", dpi=200
    )
    plt.close()

    # 3. State-wise e-waste generation analysis
    generation = pd.read_csv(
        RAW / "statewise_ewaste_generation.csv"
    )

    generation["change_mt"] = (
        generation["generation_2024_25_mt"]
        - generation["generation_2023_24_mt"]
    )

    generation["change_percent"] = (
        generation["change_mt"]
        / generation["generation_2023_24_mt"] * 100
    )

    generation.to_csv(
        PROCESSED / "statewise_ewaste_generation_analysis.csv",
        index=False
    )

    available = generation.dropna(
        subset=["generation_2024_25_mt"]
    ).sort_values("generation_2024_25_mt", ascending=False)

    plt.figure(figsize=(11, 7))
    plt.barh(
        available["state"][::-1],
        available["generation_2024_25_mt"][::-1]
    )
    plt.title("Reported State-wise E-waste Generation (FY 2024-25)")
    plt.xlabel("Metric tonnes")
    plt.ylabel("State / Union Territory")
    plt.tight_layout()
    plt.savefig(
        PLOTS / "statewise_ewaste_generation_2024_25.png",
        dpi=200
    )
    plt.close()

    # 4. Field survey status
    dealer = pd.read_csv(
        RAW / "scrap_dealer_survey_template.csv"
    )
    recycler = pd.read_csv(
        RAW / "recycler_survey_template.csv"
    )

    dealer_count = len(dealer.dropna(how="all"))
    recycler_count = len(recycler.dropna(how="all"))

    # 5. Generate final analysis summary
    lines = [
        "ELECTRONIC SCRAP AND RECYCLING RESEARCH",
        "GOVERNMENT DATA ANALYSIS SUMMARY",
        "",
        "NATIONAL E-WASTE ANALYSIS",
        f"Financial years covered: {national['financial_year'].min()} to {national['financial_year'].max()}",
        f"Latest reported generation: {national.iloc[-1]['ewaste_generated_mt']:,.2f} MT",
        f"Latest reported recycling: {national.iloc[-1]['ewaste_recycled_mt']:,.2f} MT",
        f"Latest recycling-to-generation ratio: {national.iloc[-1]['recycling_share_percent']:.2f}%",
        "",
        "STATE-WISE RECYCLING ANALYSIS",
        f"States/UTs with reported recycling data for 2024-25: {len(latest)}",
        "",
        "STATE-WISE GENERATION ANALYSIS",
        f"States/UTs with reported generation data for 2024-25: {len(available)}",
        "Missing values are treated as unavailable, not zero.",
        "",
        "FIELD SURVEY STATUS",
        f"Scrap dealer responses: {dealer_count}",
        f"Recycler responses: {recycler_count}",
        "",
        "INTERPRETATION AND LIMITATIONS",
        "National generation and recycling figures are official reported secondary data.",
        "State-wise recycling figures represent quantities processed by registered recyclers.",
        "State-wise generation figures cover only the states and years reported in the source.",
        "The reported recycling-to-generation ratio is not a verified material recovery rate.",
        "No field survey findings are claimed without actual responses."
    ]

    (REPORTS / "analysis_summary.txt").write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    return {
        "years": len(national),
        "dealer_responses": dealer_count,
        "recycler_responses": recycler_count,
        "latest_recycling_share_percent": round(
            float(national.iloc[-1]["recycling_share_percent"]), 2
        ),
        "state_generation_records": len(available)
    }