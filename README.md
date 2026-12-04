# IPL Match Analyzer

## Project Description

The **IPL Match Analyzer** is a Python-based data analysis project that analyzes Indian Premier League (IPL) match data. It uses Pandas, NumPy, and Matplotlib to process match records, calculate team statistics, analyze toss results, and visualize important IPL trends.

The project provides a menu-driven interface that allows users to explore different aspects of IPL match data and generate a text report containing analysis results.

## Features

1. **Dataset Overview** – Displays basic information about the IPL dataset, including the number of matches, columns, and other useful details.
2. **Team Performance Analysis** – Calculates and displays the total matches won by each team.
3. **Toss Analysis** – Analyzes how often the toss-winning team also wins the match.
4. **Venue Analysis** – Displays match statistics for different stadiums and venues.
5. **Top Player of the Match** – Identifies players who have received the most Player of the Match awards.
6. **Head-to-Head Analysis** – Compares the match records of two selected teams.
7. **Data Visualization** – Displays graphical representations of IPL match statistics using Matplotlib.
8. **Save Analysis Report** – Saves the analysis results into a text file named `THP1.txt`.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Google Colab

## Project Structure

    IPL-Match-Analyzer/
    │
    ├── main.py
    ├── analyzer.py
    ├── matches.csv
    ├── THP1.txt
    └── README.md

### File Description

- **main.py** – Main program that loads the dataset, handles user input, and displays the menu.
- **analyzer.py** – Contains the `IPLAnalyzer` class and methods for performing different analyses.
- **matches.csv** – Dataset containing IPL match information.
- **THP1.txt** – Generated text file containing the analysis report.
- **README.md** – Documentation of the project.

## Python Concepts Used

The following Python concepts are implemented in this project:

- **Classes and Objects:** Used to organize the analysis operations through the `IPLAnalyzer` class.
- **User-Defined Modules:** The project is divided into separate Python files for better organization.
- **Functions:** Used to perform individual analysis operations.
- **Lists, Tuples, and Dictionaries:** Used to store and manage data.
- **Loops and Conditional Statements:** Used for menu navigation and data processing.
- **Exception Handling:** Used to handle errors such as missing files and invalid user input.
- **File Handling:** Used to save analysis results into `THP1.txt`.
- **Pandas and NumPy:** Used for data loading, cleaning, processing, and calculations.
- **Matplotlib:** Used to create graphical visualizations.

## Data Analysis and Visualization

The project includes three main charts to represent IPL match statistics visually.

### 1. Bar Chart – Matches Won by Each Team

![Matches Won by Each Team](charts/team_wins.png)

**Explanation:**

- The X-axis represents the IPL teams.
- The Y-axis represents the total number of matches won.
- Each bar represents the total wins of one team.
- The chart makes it easy to compare the match-winning performance of different teams.

**Purpose:** To identify and compare the overall match-winning performance of IPL teams.

### 2. Pie Chart – Toss Winner Match Result Analysis

![Toss Winner Match Result Analysis](charts/toss_analysis.png)

**Explanation:**

- The chart represents the percentage of matches won and lost by the toss-winning team.
- **Toss Winner Won:** The team that won the toss also won the match.
- **Toss Winner Lost:** The team that won the toss lost the match.
- Each section represents the proportion of the corresponding result.

**Purpose:** To understand whether winning the toss has a relationship with winning the match.

### 3. Line Chart – Matches Played in Each IPL Season

![Matches Played in Each IPL Season](charts/season_matches.png)

**Explanation:**

- The X-axis represents the IPL seasons.
- The Y-axis represents the number of matches played in each season.
- Each point represents the total matches played in a particular season.
- The connecting line shows how the number of matches changes across seasons.

**Purpose:** To observe the changes and trends in the number of IPL matches played over different seasons.

## Installation and Execution

Follow these steps to run the project on your computer.

**Step 1: Clone the Repository**

    git clone https://github.com/Krish-cloud-47/IPL-Match-Analyzer.git

**Step 2: Open the Project Folder**

    cd IPL-Match-Analyzer

**Step 3: Install Required Libraries**

    pip install pandas numpy matplotlib

**Step 4: Run the Main Program**

    python main.py

**Note:** Make sure that `main.py`, `analyzer.py`, and `matches.csv` are present in the same project folder.

## Dataset Information

The project uses an IPL match dataset containing historical match information.

**Dataset Source:** Kaggle – IPL Complete Dataset (2008–2020)

https://www.kaggle.com/datasets/patrickb1912/ipl-complete-dataset-20082020

## Conclusion

The IPL Match Analyzer demonstrates how Python can be used for real-world data analysis. It processes IPL match data, calculates useful statistics, and presents the results through graphical visualizations.

This project provides practical experience with Python programming, data manipulation, object-oriented programming, file handling, and data visualization.

## Author

**Krish Aghara**

GitHub: https://github.com/Krish-cloud-47

**Project:** IPL Match Analyzer
