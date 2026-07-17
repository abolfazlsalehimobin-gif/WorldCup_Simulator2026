#===========================================
# Student : Abolfazl Salehi Mobin
# Student Number : 404130923
# Project Title : شبیه سازی جام جهانی
# تاریخ تحویل :1405/04/31
#===========================================
import numpy as np

class Team:
    """این کلاس وظیفه محاسبه تعداد و تفاضل گل و ریست کردن امار تیم ها را بر عهده دارد"""
    def __init__(self, name, attack, defense, rank):

        self.name = name
        self.attack = attack
        self.defense = defense
        self.rank = rank

        self.goals_for = 0  # gol zade
        self.goals_against = 0  # gol khorde
        self.points = 0  # score
        self.group = None

    @property
    def goal_difference(self):
        """تفاضل گل: گل‌های زده منهای گل‌های خورده"""
        return self.goals_for - self.goals_against

    def reset_stats(self):
        """ریست کردن آمار برای شروع یک تورنمنت جدید یا شبیه‌سازی جدید"""
        self.goals_for = 0
        self.goals_against = 0
        self.points = 0
        self.group = None

    def simulate_match(self, opponent):
        """تعداد گل های تیم را در مقابله با حریف مفایسه میکند"""

        lambda_self = (self.attack / 100) * 1.5 + (1 - opponent.defense / 100) * 0.8
        goal_number = np.random.poisson(
            max(0, lambda_self)
        )  # تابع ماکسیمم میذاریم برای اینکه حتما مثبت باشه
        return goal_number

    def __str__(self):
        return f"{self.name}   Rank : {self.rank} "

