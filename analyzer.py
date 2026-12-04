
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

class IPLAnalyzer:
    def __init__(self, data):
        self.data = data
        self.valid_matches = data[data['winner'].notna()]
        print("IPL Analyzer initialized successfully!")

    # 1. Team Performance
    def team_performance(self):
        teams = set(self.data['team1'].dropna()) | set(self.data['team2'].dropna())
        results = []
        for team in sorted(teams):
            all_matches = self.data[
                (self.data['team1'] == team) |
                (self.data['team2'] == team)
            ]
            decided_matches = self.valid_matches[
                (self.valid_matches['team1'] == team) |
                (self.valid_matches['team2'] == team)
            ]
            played = len(all_matches)
            decided = len(decided_matches)
            won = len(decided_matches[decided_matches['winner'] == team])
            percentage = won / decided * 100 if decided > 0 else 0
            results.append({
                'Team': team,
                'Played': played,
                'Decided': decided,
                'Won': won,
                'Win %': round(percentage, 2)
            })
        result_df = pd.DataFrame(results)
        print("\n===== TEAM PERFORMANCE =====")
        print(result_df.to_string(index=False))
        return result_df

    # 2. Toss Analysis
    def toss_analysis(self):
        toss_matches = self.valid_matches[self.valid_matches['toss_winner'].notna()]
        toss_won = len(toss_matches[toss_matches['toss_winner'] == toss_matches['winner']])
        toss_lost = len(toss_matches) - toss_won
        percentage = (toss_won / len(toss_matches) * 100) if len(toss_matches) > 0 else 0
        print("\n===== TOSS ANALYSIS =====")
        print("Matches with a winner:", len(self.valid_matches))
        print("Matches with valid toss data:", len(toss_matches))
        print("Toss winner won:", toss_won)
        print("Toss winner lost:", toss_lost)
        print("Toss winner win percentage:", round(percentage, 2), "%")
        return toss_won, toss_lost

    # 3. Venue Analysis
    def venue_analysis(self):
        venues = sorted(self.valid_matches['venue'].dropna().unique())
        print("\n===== AVAILABLE VENUES =====")
        for venue in venues:
            print(venue)
        venue_name = input("\nEnter venue name: ").strip()
        venue_data = self.valid_matches[
            self.valid_matches['venue'].str.lower() == venue_name.lower()
        ].copy()
        if venue_data.empty:
            print("Venue not found. Please try again.")
            return

        venue_data = venue_data[
            venue_data['toss_winner'].notna() &
            venue_data['toss_decision'].notna()
        ].copy()

        venue_data['first_batting_team'] = np.where(
            venue_data['toss_decision'].str.lower() == 'bat',
            venue_data['toss_winner'],
            np.where(
                venue_data['toss_decision'].str.lower() == 'field',
                np.where(
                    venue_data['team1'] == venue_data['toss_winner'],
                    venue_data['team2'],
                    venue_data['team1']
                ),
                None
            )
        )
        venue_data = venue_data[venue_data['first_batting_team'].notna()]
        batting_wins = len(venue_data[venue_data['winner'] == venue_data['first_batting_team']])
        fielding_wins = len(venue_data) - batting_wins
        total = len(venue_data)
        batting_percentage = batting_wins / total * 100 if total else 0
        fielding_percentage = fielding_wins / total * 100 if total else 0

        print("\n===== VENUE ANALYSIS =====")
        print("Venue:", venue_name)
        print("Matches analysed:", total)
        print("Won batting first:", batting_wins, f"({batting_percentage:.2f}%)")
        print("Won fielding first:", fielding_wins, f"({fielding_percentage:.2f}%)")

    # 4. Top 10 Players
    def top_players(self):
        players = self.valid_matches[
            self.valid_matches['player_of_match'].notna() &
            (self.valid_matches['player_of_match'] != 'Unknown')
        ]
        top_10 = players['player_of_match'].value_counts().head(10)
        result_df = top_10.reset_index()
        result_df.columns = ['Player', 'Awards']
        print("\n===== TOP 10 PLAYER OF THE MATCH WINNERS =====")
        print(result_df.to_string(index=False))
        return result_df

    # 5. Head-to-Head
    def head_to_head(self):
        teams = set(self.data['team1'].dropna()) | set(self.data['team2'].dropna())
        print("\n===== AVAILABLE TEAMS =====")
        for team in sorted(teams):
            print(team)
        team_lookup = {team.lower(): team for team in teams}
        team1_input = input("\nEnter first team: ").strip()
        team2_input = input("Enter second team: ").strip()

        if team1_input.lower() not in team_lookup:
            print("First team not found. Please try again.")
            return
        if team2_input.lower() not in team_lookup:
            print("Second team not found. Please try again.")
            return

        team1 = team_lookup[team1_input.lower()]
        team2 = team_lookup[team2_input.lower()]
        if team1 == team2:
            print("Please enter two different teams.")
            return

        matches = self.data[
            ((self.data['team1'] == team1) & (self.data['team2'] == team2)) |
            ((self.data['team1'] == team2) & (self.data['team2'] == team1))
        ]
        team1_wins = len(matches[matches['winner'] == team1])
        team2_wins = len(matches[matches['winner'] == team2])
        no_result = len(matches) - team1_wins - team2_wins

        print("\n===== HEAD-TO-HEAD RECORD =====")
        print("Matches played:", len(matches))
        print(team1, "won:", team1_wins)
        print(team2, "won:", team2_wins)
        print("No result:", no_result)

    # 6. Display Charts
    def show_charts(self):
        team_wins = self.valid_matches['winner'].value_counts()
        plt.figure(figsize=(12, 6))
        team_wins.plot(kind='bar')
        plt.title("IPL Wins by Each Team")
        plt.xlabel("Teams")
        plt.ylabel("Number of Wins")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()

        toss_won, toss_lost = self.toss_analysis()
        if toss_won + toss_lost > 0:
            plt.figure(figsize=(7, 7))
            plt.pie([toss_won, toss_lost], labels=['Toss Winner Won', 'Toss Winner Lost'], autopct='%1.1f%%', startangle=90)
            plt.title("Does Winning the Toss Help?")
            plt.show()

        season_matches = self.data['season'].value_counts()
        season_matches = season_matches.sort_index(key=lambda x: x.astype(str))
        plt.figure(figsize=(10, 5))
        plt.plot(season_matches.index.astype(str), season_matches.values, marker='o')
        plt.title("IPL Matches Played in Each Season")
        plt.xlabel("Season")
        plt.ylabel("Number of Matches")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    # 7. Save Report
    def save_report(self):
        file_name = input("\nEnter file name: ").strip()
        if not file_name:
            print("File name cannot be empty.")
            return
        if not file_name.endswith('.txt'):
            file_name += '.txt'

        report = []
        report.append("========== IPL MATCH ANALYZER REPORT ==========")
        report.append(f"\nTotal matches: {len(self.data)}")
        report.append(f"Matches with a winner: {len(self.valid_matches)}")
        seasons = sorted(self.data['season'].dropna().unique(), key=str)
        report.append(f"Seasons covered: {', '.join(map(str, seasons))}")

        report.append("\n===== TEAM PERFORMANCE =====")
        team_results = self.team_performance()
        report.append(team_results.to_string(index=False))

        toss_matches = self.valid_matches[self.valid_matches['toss_winner'].notna()]
        toss_won = len(toss_matches[toss_matches['toss_winner'] == toss_matches['winner']])
        toss_lost = len(toss_matches) - toss_won
        percentage = toss_won / len(toss_matches) * 100 if len(toss_matches) else 0

        report.append("\n===== TOSS ANALYSIS =====")
        report.append(f"Toss winner won: {toss_won}")
        report.append(f"Toss winner lost: {toss_lost}")
        report.append(f"Toss win percentage: {percentage:.2f}%")

        players = self.valid_matches[
            self.valid_matches['player_of_match'].notna() &
            (self.valid_matches['player_of_match'] != 'Unknown')
        ]
        report.append("\n===== TOP 10 PLAYERS =====")
        report.append(players['player_of_match'].value_counts().head(10).to_string())

        try:
            with open(file_name, 'w') as file:
                file.write('\n'.join(report))
            print("\nReport saved successfully:", file_name)
        except OSError as e:
            print("Unable to save report:", e)
