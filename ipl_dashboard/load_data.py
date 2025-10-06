import pandas as pd
import os
import django
from datetime import datetime
from pathlib import Path
import numpy as np

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ipl_dashboard.settings')
django.setup()

from api.models import Match, Delivery

BASE_DIR = Path(__file__).resolve().parent

def load_matches():
    df = pd.read_csv(BASE_DIR / 'matches.csv')
    for index, row in df.iterrows():
        try:
            winner = row['winner'] if pd.notna(row['winner']) else None
            player_of_match = row['player_of_match'] if pd.notna(row['player_of_match']) else None
            city = row['city'] if pd.notna(row['city']) else None

            date_str = row['date']
            if pd.notna(date_str):
                try:
                    date = datetime.strptime(date_str, '%Y-%m-%d').date()
                except ValueError:
                    date = datetime.strptime(date_str, '%d/%m/%Y').date()
            else:
                date = None

            Match.objects.create(
                id=row['id'],
                season=row['season'],
                city=city,
                date=date,
                team1=row['team1'],
                team2=row['team2'],
                toss_winner=row['toss_winner'],
                toss_decision=row['toss_decision'],
                result=row['result'],
                winner=winner,
                win_by_runs=row['win_by_runs'] if pd.notna(row['win_by_runs']) else 0,
                win_by_wickets=row['win_by_wickets'] if pd.notna(row['win_by_wickets']) else 0,
                player_of_match=player_of_match,
                venue=row['venue']
            )
        except Exception as e:
            print(f"Error loading match {index}: {e}")
            continue
    print("Matches data loaded successfully")

def load_deliveries():
    df = pd.read_csv(BASE_DIR / 'deliveries.csv')
    for index, row in df.iterrows():
        try:
            Delivery.objects.create(
                match_id=row['match_id'],
                inning=row['inning'],
                batting_team=row['batting_team'],
                bowling_team=row['bowling_team'],
                over=row['over'],
                ball=row['ball'],
                batsman=row['batsman'],
                bowler=row['bowler'],
                wide_runs=row['wide_runs'] if pd.notna(row['wide_runs']) else 0,
                bye_runs=row['bye_runs'] if pd.notna(row['bye_runs']) else 0,
                legbye_runs=row['legbye_runs'] if pd.notna(row['legbye_runs']) else 0,
                noball_runs=row['noball_runs'] if pd.notna(row['noball_runs']) else 0,
                penalty_runs=row['penalty_runs'] if pd.notna(row['penalty_runs']) else 0,
                batsman_runs=row['batsman_runs'] if pd.notna(row['batsman_runs']) else 0,
                extra_runs=row['extra_runs'] if pd.notna(row['extra_runs']) else 0,
                total_runs=row['total_runs'] if pd.notna(row['total_runs']) else 0
            )
        except Exception as e:
            print(f"Error loading delivery {index}: {e}")
            continue
    print("Deliveries data loaded successfully")

if __name__ == '__main__':
    print("Starting data import...")
    load_matches()
    load_deliveries()
    print("Data import completed")