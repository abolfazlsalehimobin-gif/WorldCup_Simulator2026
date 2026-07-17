#===========================================
# Student : Abolfazl Salehi Mobin
# Student Number : 404130923
# Project Title : شبیه سازی جام جهانی
# تاریخ تحویل :1405/04/31
#===========================================

from random import random
from src.match import Match

class Group:
    
    """همه کار های گروهی از جمله چیدن مسابقات و بازی کردن تیم ها
    و مرتب کردن رنکینگ و بازگرداندن دو تیم صعود کننده را بر عهده دارد"""
 
    def __init__(self, name, teams):
        self.name = name
        self.teams = teams
        self.matches = []
        self.make_match()

    def make_match(self):
        """
        ساختن مسابقات گروهی  که هر تبم یکبار با تیم های دیگر بازی کند
        در این تابع فقط تیم هایی قرار است با هم بازی کنند ساخته میشود
        """
        size_team = len(self.teams)

        for i in range(size_team):
            for j in range(i + 1, size_team):
                team1 = self.teams[i]
                team2 = self.teams[j]

                ready_matches = Match(team1, team2, is_knockout=False)
                self.matches.append(ready_matches)

    def play_group(self, show=True):
        """انجام بازی های گروهی"""
        
        if show:
            print (f"\n *** Starting Matches for Group {self.name} ***")

        for p in self.matches:
            p.play()
            
            if show:
                print (f" {p.team1.name:<14} {p.goal1} - {p.goal2:<6} {p.team2.name}")

    def get_ranking(self):
        """مرتب کردن تیم ها بر اساس رنکینگ در گروه"""

        self.teams.sort(
            key=lambda s: (s.points, s.goal_difference, s.goals_for, random()),
            reverse=True,
        )
        return self.teams

    def advance_teams(self):
        """بازگزداندن دو تیم صعود کننده"""
        rank = self.get_ranking()
        return rank[0], rank[1]

