
import pandas as pd
from analyzer import IPLAnalyzer

# Load and clean dataset
def load_dataset():
    try:
        df = pd.read_csv('matches.csv')

        # Clean text columns
        text_columns = df.select_dtypes(include='object').columns
        for column in text_columns:
            df[column] = df[column].str.strip()
            df[column] = df[column].str.replace(r'\s+', ' ', regex=True)

        # Handle missing descriptive values
        for column in ['venue', 'city', 'player_of_match']:
            if column in df.columns:
                df[column] = df[column].fillna('Unknown')

        print("\nDataset loaded successfully!")
        return df
    except FileNotFoundError:
        print("Error: matches.csv file not found!")
        print("Please place matches.csv in the project folder.")
        return None
    except Exception as e:
        print("Error loading dataset:", e)
        return None

# Dataset Overview
def dataset_overview(df):
    print("\n===== DATASET OVERVIEW =====")
    print("\nFirst 5 Rows:")
    print(df.head().to_string(index=False))
    print("\nDataset Shape:")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])
    print("\nColumn Names:")
    print(list(df.columns))
    print("\nData Types:")
    print(df.dtypes)
    print("\nMissing Values:")
    print(df.isnull().sum())
    print("\nSeasons Covered:")
    print(sorted(df['season'].dropna().unique(), key=str))

# Main Menu
def main_menu(analyzer, df):
    valid_choices = (0, 1, 2, 3, 4, 5, 6, 7, 8)
    while True:
        print("\n========== IPL MATCH ANALYZER ==========")
        print("1. Dataset overview")
        print("2. Team performance")
        print("3. Toss analysis")
        print("4. Venue analysis")
        print("5. Top Player of the Match winners")
        print("6. Head-to-head record")
        print("7. Show charts")
        print("8. Save report")
        print("0. Exit")

        choice = input("\nEnter your choice: ")
        try:
            choice = int(choice)
            if choice not in valid_choices:
                print("\nInvalid input. Please enter a number from 0 to 8.")
                continue

            if choice == 1:
                dataset_overview(df)
            elif choice == 2:
                analyzer.team_performance()
            elif choice == 3:
                analyzer.toss_analysis()
            elif choice == 4:
                analyzer.venue_analysis()
            elif choice == 5:
                analyzer.top_players()
            elif choice == 6:
                analyzer.head_to_head()
            elif choice == 7:
                analyzer.show_charts()
            elif choice == 8:
                analyzer.save_report()
            elif choice == 0:
                print("\nThank you for using IPL Match Analyzer!")
                break
        except ValueError:
            print("\nInvalid input. Please enter a number from 0 to 8.")
        except Exception as e:
            print("\nAn error occurred:", e)

# Main Program
if __name__ == "__main__":
    df = load_dataset()
    if df is not None:
        required_columns = [
            'team1', 'team2', 'winner',
            'toss_winner', 'toss_decision',
            'venue', 'season', 'player_of_match'
        ]
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            print("Dataset is missing required columns:", missing_columns)
        else:
            analyzer = IPLAnalyzer(df)
            main_menu(analyzer, df)
