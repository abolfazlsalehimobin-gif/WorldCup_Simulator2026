#===========================================
# Student : Abolfazl Salehi Mobin
# Student Number : 404130923
# Project Title : شبیه سازی جام جهانی
# تاریخ تحویل :1405/04/31
#===========================================

from random import random
import numpy as np 

class Match:
    """این کلاس وظیفه انجام بازی ها چه گروهی و چه حذفی را بر عهده دارد"""
    def __init__(self, team1, team2, is_knockout=False):
        self.team1 = team1
        self.team2 = team2
        self.is_knockout = is_knockout
        
        self.penalty_winner = None
        self.penalty_team1 = None
        self.penalty_team2 = None
        self.winner = None

        self.goal1 = 0
        self.goal2 = 0

    def play(self):
        """انجام بازی ها"""

        self.goal1 = self.team1.simulate_match(self.team2)
        self.goal2 = self.team2.simulate_match(self.team1)

        if self.goal1 > self.goal2:
            self.winner = self.team1
        elif self.goal1 < self.goal2:
            self.winner = self.team2
        else:
            if self.is_knockout:
                self.extra_time()

                if self.goal1 > self.goal2:
                    self.winner = self.team1
                elif self.goal1 < self.goal2:
                    self.winner = self.team2
                else:
                    self.penalty_shot()
                    self.winner = self.team1 if self.penalty_winner == 1 else self.team2
            else:
                self.winner = None

        self.update_stats()  # ta dar akhar gol koli tim ha dar in mosabeghe sabt beshe

        if not self.is_knockout:
            self.update_points()

    def extra_time(self):
        """محاسبه گل های وقت اضافه در صورت تساوی در مرحله حذفی"""

        lambda1 = (
            (self.team1.attack / 100) * 1.5 + (1 - self.team2.defense / 100) * 0.8
        ) * 0.33

        lambda2 = (
            (self.team2.attack / 100) * 1.5 + (1 - self.team1.defense / 100) * 0.8
        ) * 0.33

        extra_goal1 = np.random.poisson(lambda1)
        extra_goal2 = np.random.poisson(lambda2)

        self.goal1 += extra_goal1
        self.goal2 += extra_goal2

    def update_stats(self):
        """اپدیت گل های بازی"""

        self.team1.goals_for += self.goal1
        self.team2.goals_for += self.goal2
        self.team1.goals_against += self.goal2
        self.team2.goals_against += self.goal1

    def update_points(self):
        """اپدیت امتیازات در صورت بودن در مرحله گروهی"""

        if self.goal1 > self.goal2:
            self.team1.points += 3
        elif self.goal1 < self.goal2:
            self.team2.points += 3
        else:
            self.team1.points += 1
            self.team2.points += 1

    def penalty_shot(self):
        """انجام پنالتی ها در صورت تساوی در وقت های اضافه"""
        p1 = 0
        p2 = 0

        for i in range(5):  # 5 penalty for after 30 minute
            if random() < self.penalty_get(self.team1, self.team2):
                p1 += 1
            if random() < self.penalty_get(self.team2, self.team1):
                p2 += 1

        while p1 == p2:  # 1 vs 1 penalty after 5 penalty
            if random() < self.penalty_get(self.team1, self.team2):
                p1 += 1
            if random() < self.penalty_get(self.team2, self.team1):
                p2 += 1
                
        self.penalty_team1 = p1
        self.penalty_team2 = p2

        self.penalty_winner = 1 if p1 > p2 else 2

    def penalty_get(self, attacker, defender):
        """احتمال گل شدن پنالتی ها برای هر تیم را برمیگرداند"""
        P = 0.75 + (attacker.attack - defender.defense) / 250

        if P < 0.6:
            return 0.6
        elif P > 0.9:
            return 0.9
        return P

