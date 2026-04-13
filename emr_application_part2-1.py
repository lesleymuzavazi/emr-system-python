
import requests
import pandas as pd
import matplotlib.pyplot as plt
import random
from datetime import datetime

# -------------------------------------------------------------------
# Configuration
# -------------------------------------------------------------------
API_URL = "https://jsonplaceholder.typicode.com/users"

# Output file names
ANALYSIS_SUMMARY_FILE = "analysis_summary.txt"
FILTERED_ANALYSIS_SUMMARY_FILE = "filtered_analysis_summary.txt"
CONDITION_BAR_FILE = "conditions_plot.png"
CONDITION_PIE_FILE = "conditions_pie.png"
AGE_HIST_FILE = "age_distribution.png"
FILTERED_AGE_HIST_FILE = "filtered_age_distribution.png"


# -------------------------------------------------------------------
# Helper: validated integer input (for ages and menu options)
# -------------------------------------------------------------------
def get_valid_int(prompt_text, min_value=None, max_value=None):
    """
    Prompt the user for an integer, with optional min/max validation.
    Re-prompts until a valid integer is entered.
    """
    while True:
        user_input = input(prompt_text).strip()
        if not user_input.isdigit():
            print("Invalid input. Please enter a whole number.")
            continue

        value = int(user_input)

        if min_value is not None and value < min_value:
            print(f"Please enter a value greater than or equal to {min_value}.")
            continue

        if max_value is not None and value > max_value:
            print(f"Please enter a value less than or equal to {max_value}.")
            continue

        return value


# -------------------------------------------------------------------
# Function: Fetch and clean data
# -------------------------------------------------------------------
def fetch_and_clean_data(url):
    """
    Fetch JSON data from the given URL and return a cleaned pandas DataFrame.

    Cleaning steps:
    - Standardize 'name' to title case
    - Standardize 'email' to lower case
    - Simulate an 'age' column (integer between 0 and 100) if missing
    """
    try:
        print("\n[INFO] Requesting patient data from API...")
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad status codes

        data = response.json()
        df = pd.DataFrame(data)

        # Basic sanity check
        if df.empty:
            print("Warning: The API returned no data.")
            return pd.DataFrame()

        # Clean string fields
        if "name" in df.columns:
            df["name"] = (
                df["name"]
                .astype(str)
                .str.strip()
                .str.title()
            )

        if "email" in df.columns:
            df["email"] = (
                df["email"]
                .astype(str)
                .str.strip()
                .str.lower()
            )

        # Simulate ages (0–100) if no age column exists
        if "age" not in df.columns:
            random.seed(42)  # Make ages reproducible for grading
            df["age"] = [random.randint(0, 100) for _ in range(len(df))]

        print(f"[INFO] Successfully fetched and cleaned {len(df)} patient records.")
        return df

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred while fetching data: {http_err}")
        return pd.DataFrame()
    except requests.exceptions.ConnectionError:
        print("Error: Failed to connect to the API. Please check your network connection.")
        return pd.DataFrame()
    except requests.exceptions.Timeout:
        print("Error: The API request timed out.")
        return pd.DataFrame()
    except requests.exceptions.RequestException as err:
        print(f"Unexpected error during API request: {err}")
        return pd.DataFrame()
    except ValueError as err:
        print(f"Error decoding JSON data: {err}")
        return pd.DataFrame()


# -------------------------------------------------------------------
# Helper: Simulate conditions
# -------------------------------------------------------------------
def simulate_condition_frequencies(num_patients):
    """
    Simulate condition frequencies for demonstration purposes.

    Conditions:
    - Flu
    - Hypertension
    - Diabetes
    """
    if num_patients <= 0:
        return {}

    conditions = ["Flu", "Hypertension", "Diabetes"]
    condition_counts = {cond: 0 for cond in conditions}

    for _ in range(num_patients):
        chosen = random.choice(conditions)
        condition_counts[chosen] += 1

    return condition_counts


# -------------------------------------------------------------------
# Function: Analyze data
# -------------------------------------------------------------------
def analyze_data(df):
    """
    Analyze the given DataFrame and return a dictionary with:
    - total_patients
    - unique_domains
    - condition_counts (simulated)
    - average_age
    """
    if df is None or df.empty:
        print("Warning: No data available to analyze.")
        return {
            "total_patients": 0,
            "unique_domains": 0,
            "condition_counts": {},
            "average_age": None,
        }

    try:
        total_patients = len(df)

        # Unique email domains
        if "email" not in df.columns:
            print("Warning: 'email' column is missing. Unique domains set to 0.")
            unique_domains = 0
        else:
            domains = (
                df["email"]
                .astype(str)
                .str.split("@", expand=True)
            )
            if domains.shape[1] > 1:
                unique_domains = domains[1].nunique()
            else:
                unique_domains = 0

        # Simulated condition frequencies
        condition_counts = simulate_condition_frequencies(total_patients)

        # Average age
        if "age" in df.columns:
            average_age = float(df["age"].mean())
        else:
            average_age = None

        analysis = {
            "total_patients": total_patients,
            "unique_domains": unique_domains,
            "condition_counts": condition_counts,
            "average_age": average_age,
        }
        return analysis

    except KeyError as err:
        print(f"Error: Missing key in data during analysis: {err}")
        return {
            "total_patients": 0,
            "unique_domains": 0,
            "condition_counts": {},
            "average_age": None,
        }
    except Exception as err:
        print(f"Unexpected error during analysis: {err}")
        return {
            "total_patients": 0,
            "unique_domains": 0,
            "condition_counts": {},
            "average_age": None,
        }


# -------------------------------------------------------------------
# Visualizations
# -------------------------------------------------------------------
def visualize_condition_bar_chart(condition_counts, output_path=CONDITION_BAR_FILE):
    """
    Create a bar chart of condition frequencies and save to file.
    """
    if not condition_counts:
        print("No condition data available to visualize (bar chart).")
        return

    try:
        conditions = list(condition_counts.keys())
        counts = list(condition_counts.values())

        plt.figure(figsize=(8, 6))
        plt.bar(conditions, counts)
        plt.xlabel("Conditions")
        plt.ylabel("Number of Patients")
        plt.title("Prevalence of Conditions in EMR Data (Bar Chart)")
        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()
        print(f"[INFO] Bar chart saved to '{output_path}'.")
    except Exception as err:
        print(f"Error while creating or saving the bar chart: {err}")


def visualize_condition_pie_chart(condition_counts, output_path=CONDITION_PIE_FILE):
    """
    NEW FEATURE: Create a pie chart of condition frequencies and save to file.
    """
    if not condition_counts:
        print("No condition data available to visualize (pie chart).")
        return

    try:
        labels = list(condition_counts.keys())
        sizes = list(condition_counts.values())

        plt.figure(figsize=(6, 6))
        plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90)
        plt.title("Prevalence of Conditions in EMR Data (Pie Chart)")
        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()
        print(f"[INFO] Pie chart saved to '{output_path}'.")
    except Exception as err:
        print(f"Error while creating or saving the pie chart: {err}")


def visualize_age_distribution(df, output_path=AGE_HIST_FILE):
    """
    NEW FEATURE: Create and save a histogram of patient ages.
    """
    if df is None or df.empty or "age" not in df.columns:
        print("No age data available to visualize (histogram).")
        return

    try:
        plt.figure(figsize=(8, 6))
        plt.hist(df["age"], bins=10)
        plt.xlabel("Age")
        plt.ylabel("Number of Patients")
        plt.title("Age Distribution of Patients")
        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()
        print(f"[INFO] Age distribution histogram saved to '{output_path}'.")
    except Exception as err:
        print(f"Error while creating or saving the age histogram: {err}")


# -------------------------------------------------------------------
# Function: Save analysis to file
# -------------------------------------------------------------------
def save_analysis(analysis, output_path, is_filtered=False, age_filter_range=None):
    """
    Save the analysis summary to a text file.

    Parameters:
    - analysis: dictionary returned by analyze_data()
    - output_path: file name to save summary
    - is_filtered: whether this summary is for filtered data
    - age_filter_range: optional (min_age, max_age) tuple for context
    """
    try:
        with open(output_path, "w", encoding="utf-8") as file:
            file.write("Norton Hospital EMR System - Analysis Summary\n")
            file.write("============================================\n\n")

            if is_filtered and age_filter_range is not None:
                file.write(f"FILTERED RESULTS for Age Range: {age_filter_range[0]}–{age_filter_range[1]}\n\n")
            elif is_filtered:
                file.write("FILTERED RESULTS\n\n")
            else:
                file.write("OVERALL RESULTS\n\n")

            file.write(f"Total Patients: {analysis.get('total_patients', 0)}\n")
            file.write(f"Unique Email Domains: {analysis.get('unique_domains', 0)}\n")

            avg_age = analysis.get("average_age", None)
            if avg_age is not None:
                file.write(f"Average Age: {avg_age:.1f} years\n")
            else:
                file.write("Average Age: N/A\n")

            file.write("\nCondition Frequencies:\n")
            condition_counts = analysis.get("condition_counts", {})
            if not condition_counts:
                file.write("- No condition data available.\n")
            else:
                for condition, count in condition_counts.items():
                    file.write(f"- {condition}: {count}\n")

            # Recommendation
            if condition_counts:
                max_condition, max_count = max(
                    condition_counts.items(),
                    key=lambda x: x[1]
                )
                if max_count > 3:
                    recommendation = (
                        f"Recommendation: Focus on {max_condition} "
                        f"as it affects {max_count} patients."
                    )
                else:
                    recommendation = (
                        "Recommendation: Continue monitoring condition trends; "
                        "no single condition exceeds the threshold."
                    )
            else:
                recommendation = (
                    "Recommendation: Unable to provide a recommendation because "
                    "no condition data are available."
                )

            file.write("\n" + recommendation + "\n")

            # Visualization info (always mention expected files)
            file.write("\nVisualization Files:\n")
            file.write(f"- Bar chart: {CONDITION_BAR_FILE}\n")
            file.write(f"- Pie chart: {CONDITION_PIE_FILE}\n")
            if is_filtered:
                file.write(f"- Age histogram: {FILTERED_AGE_HIST_FILE}\n")
            else:
                file.write(f"- Age histogram: {AGE_HIST_FILE}\n")

        print(f"[INFO] Analysis summary saved to '{output_path}'.")
    except IOError as err:
        print(f"Error saving analysis to file: {err}")


# -------------------------------------------------------------------
# Function: Print formatted summary (for screenshots)
# -------------------------------------------------------------------
def print_summary(analysis, is_filtered=False, age_filter_range=None):
    """
    Print a formatted summary of the analysis to the terminal, including:
    - results
    - recommendation
    - visualization file confirmations
    """
    print("\nNorton Hospital EMR System")
    print("===================================")

    if is_filtered and age_filter_range is not None:
        print(f"FILTERED ANALYSIS (Age {age_filter_range[0]}–{age_filter_range[1]})")
    elif is_filtered:
        print("FILTERED ANALYSIS")
    else:
        print("OVERALL ANALYSIS")

    print("\nAnalysis Results:")
    print(f"- Total Patients: {analysis.get('total_patients', 0)}")
    print(f"- Unique Email Domains: {analysis.get('unique_domains', 0)}")

    avg_age = analysis.get("average_age", None)
    if avg_age is not None:
        print(f"- Average Age: {avg_age:.1f} years")
    else:
        print("- Average Age: N/A")

    print("\nCondition Frequencies:")
    condition_counts = analysis.get("condition_counts", {})
    if not condition_counts:
        print("- No condition data available.")
    else:
        for condition, count in condition_counts.items():
            print(f"- {condition}: {count}")

    # Recommendation
    if condition_counts:
        max_condition, max_count = max(
            condition_counts.items(),
            key=lambda x: x[1]
        )
        if max_count > 3:
            print(
                f"\nRecommendation: Focus on {max_condition} "
                f"as it affects {max_count} patients."
            )
        else:
            print(
                "\nRecommendation: Continue monitoring condition trends; "
                "no single condition exceeds the threshold."
            )
    else:
        print(
            "\nRecommendation: No condition data available for decision-making."
        )

    print("\nVisualization Files Generated/Expected:")
    print(f"- {CONDITION_BAR_FILE}: Bar chart of condition prevalence")
    print(f"- {CONDITION_PIE_FILE}: Pie chart of condition prevalence")
    if is_filtered:
        print(f"- {FILTERED_AGE_HIST_FILE}: Histogram of filtered age distribution")
    else:
        print(f"- {AGE_HIST_FILE}: Histogram of overall age distribution")

    if is_filtered and age_filter_range is not None:
        print(f"\nSummary saved as: {FILTERED_ANALYSIS_SUMMARY_FILE}")
    else:
        print(f"\nSummary saved as: {ANALYSIS_SUMMARY_FILE}")


# -------------------------------------------------------------------
# NEW FEATURE: Filter patients by age range
# -------------------------------------------------------------------
def filter_patients_by_age(df):
    """
    Filter patients by a user-provided age range with input validation.

    Returns:
    - filtered_df: DataFrame with patients in the age range
    - (min_age, max_age): tuple with the range used, or None if no data
    """
    if df is None or df.empty or "age" not in df.columns:
        print("No age data available. Please fetch data first.")
        return pd.DataFrame(), None

    print("\n=== Age Range Filter ===")
    min_age = get_valid_int("Enter minimum age (0–120): ", min_value=0, max_value=120)
    max_age = get_valid_int("Enter maximum age (0–120): ", min_value=0, max_value=120)

    if min_age > max_age:
        print("Note: Minimum age is greater than maximum age. Swapping values.")
        min_age, max_age = max_age, min_age

    filtered_df = df[(df["age"] >= min_age) & (df["age"] <= max_age)]

    print(f"[INFO] Found {len(filtered_df)} patients between ages {min_age} and {max_age}.")
    return filtered_df, (min_age, max_age)


# -------------------------------------------------------------------
# Main Program (Menu Interface)
# -------------------------------------------------------------------
def main():
    """
    Main menu-driven loop for the Norton Hospital EMR System.
    """
    df = pd.DataFrame()          # full patient data
    filtered_df = pd.DataFrame() # filtered by age

    print("\nWelcome to the Norton Hospital EMR System")

    while True:
        print("\nPlease choose an option:")
        print("1. Fetch new patient data")
        print("2. View overall analysis and visualizations")
        print("3. Filter patients by age range and view filtered analysis (NEW)")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        # -----------------------------------------
        # Option 1: Fetch data
        # -----------------------------------------
        if choice == "1":
            df = fetch_and_clean_data(API_URL)
            filtered_df = pd.DataFrame()  # Reset any previous filter
            if not df.empty:
                print("Patient data fetched and cleaned successfully.")
                print(f"Records loaded: {len(df)}")
            else:
                print("Failed to fetch patient data. Please try again or check your connection.")

        # -----------------------------------------
        # Option 2: Overall analysis
        # -----------------------------------------
        elif choice == "2":
            if df.empty:
                print("No data available. Please choose option 1 to fetch patient data first.")
                continue

            analysis = analyze_data(df)

            # Generate all visualizations for overall data
            visualize_condition_bar_chart(analysis.get("condition_counts", {}), CONDITION_BAR_FILE)
            visualize_condition_pie_chart(analysis.get("condition_counts", {}), CONDITION_PIE_FILE)
            visualize_age_distribution(df, AGE_HIST_FILE)

            # Save and print summary (overall)
            save_analysis(analysis, ANALYSIS_SUMMARY_FILE, is_filtered=False)
            print_summary(analysis, is_filtered=False)

        # -----------------------------------------
        # Option 3: Filtered analysis
        # -----------------------------------------
        elif choice == "3":
            if df.empty:
                print("No data available. Please choose option 1 to fetch patient data first.")
                continue

            filtered_df, age_range = filter_patients_by_age(df)
            if filtered_df.empty:
                print("No patients found in that age range. Try another filter.")
                continue

            filtered_analysis = analyze_data(filtered_df)

            # Generate visualizations for filtered data
            visualize_condition_bar_chart(filtered_analysis.get("condition_counts", {}), CONDITION_BAR_FILE)
            visualize_condition_pie_chart(filtered_analysis.get("condition_counts", {}), CONDITION_PIE_FILE)
            visualize_age_distribution(filtered_df, FILTERED_AGE_HIST_FILE)

            # Save and print summary (filtered)
            save_analysis(
                filtered_analysis,
                FILTERED_ANALYSIS_SUMMARY_FILE,
                is_filtered=True,
                age_filter_range=age_range,
            )
            print_summary(filtered_analysis, is_filtered=True, age_filter_range=age_range)

        # -----------------------------------------
        # Option 4: Exit
        # -----------------------------------------
        elif choice == "4":
            exit_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"Thanks for visiting the EMR System. See you next time! Session ended at {exit_time}.")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
