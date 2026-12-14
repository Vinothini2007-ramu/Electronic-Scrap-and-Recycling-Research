from src.analysis import run_analysis

if __name__ == "__main__":
    print("Running Electronic Scrap and Recycling Research analysis...")
    result = run_analysis()
    print("Completed.")
    print("Summary:", result)
    print("Graphs: outputs/plots/")
    print("Reports: outputs/reports/")
