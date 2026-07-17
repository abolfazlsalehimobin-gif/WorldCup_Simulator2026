#===========================================
# Student : Abolfazl Salehi Mobin
# Student Number : 404130923
# Project Title : شبیه سازی جام جهانی
# تاریخ تحویل :1405/04/31
#===========================================

from src.match import Match
from src.group import Group
from src.Knockout_Stage import KnockoutStage
from src.team import Team 

from random import shuffle
import csv 

import matplotlib.pyplot as mpl 

class WorldCupSimulator:
    """این کلاس کل جام جهانی را مدیریت مبکند"""
    
    def __init__(self):
        """گروه ها تیم ها و هر مرحله را مقدار دهی میکند"""
        self.teams = []
        self.groups = []

        self.round_of_16 = None
        self.quarterfinals = None
        self.semifinals = None
        self.final = None
        self.champion = None

    def load_teams_from_csv(self, filename):
        """تیم ها را از فایل میخواند و اطلاعات ان را دسته بندی میکند"""
        self.teams.clear()

        try:
            team_file = open(filename, "r")  # r for reading file

        except FileNotFoundError:
            print("The file did not open!")
            return

        read = csv.DictReader(team_file)

        for row in read:

            team = Team(
                row["name"], int(row["attack"]), int(row["defense"]), int(row["rank"])
            )
            self.teams.append(team)

        team_file.close()

        print(f"{len(self.teams)} teams loaded.")

    def seed_and_draw_groups(self):
        """گروه ها را میسازد و ان ها را سید بندی میکند و در گروه های تصادفی قرار میدهد"""
        self.teams.sort(key=lambda r: r.rank)

        seed1 = self.teams[:8]
        seed2 = self.teams[8:16]
        seed3 = self.teams[16:24]
        seed4 = self.teams[24:32]

        name_groups = ["A", "B", "C", "D", "E", "F", "G", "H"]
        self.groups.clear()
        shuffle(seed1)
        shuffle(seed2)
        shuffle(seed3)
        shuffle(seed4)

        for i in range(8):
            teams = []
            teams.append(seed1[i])
            teams.append(seed2[i])
            teams.append(seed3[i])
            teams.append(seed4[i])

            group = Group(name_groups[i], teams)
            self.groups.append(group)

    def run_group_stage(self, show= True):  
        """یازی های گروهی را انجام میدهد و دو تیم را برای صعود ذخیره میکند"""

        climbers = []  # صعود کنندگان
        
        
        for group in self.groups:

            group.play_group(show)
            ranking = group.get_ranking()
            
            if show :
                print (f"\nGroup {group.name} standings")
                print ("+----+----------------+------+------+------+")

                print (f"|{"*":<3} | {'Team':<14} | {'GD':<4} | {'GF':<4} | {'Pts':<4} |")
                print ("+----+----------------+------+------+------+")

            
                for i,team in enumerate(ranking, start=1):
                    gd = f"{team.goal_difference:+d}"
                    print (
                        f"| {i:<2} | {team.name:<14} | {gd:<4} | {team.goals_for:<4} | {team.points:<4} |"
                    )

                    print ("+----+----------------+------+------+------+")

            climb1, climb2 = group.advance_teams()
            climbers.append(climb1)
            climbers.append(climb2)

        return climbers

    def setup_knockout_bracket(self, climbers):  
        """مسابقات یک هشتم را برای بازی اماده سازی میکند"""
        
        games_round16 = []

        games_round16.append(Match(climbers[0], climbers[3], True))
        games_round16.append(Match(climbers[4], climbers[7], True))
        games_round16.append(Match(climbers[8], climbers[11], True))
        games_round16.append(Match(climbers[12], climbers[15], True))

        games_round16.append(Match(climbers[2], climbers[1], True))
        games_round16.append(Match(climbers[6], climbers[5], True))
        games_round16.append(Match(climbers[10], climbers[9], True))
        games_round16.append(Match(climbers[14], climbers[13], True))

        self.round_of_16 = KnockoutStage("1/8 Finals", games_round16)

        return self.round_of_16

    def run_knockout_stage(self, show= True):       
        """مسابقات بعدی دور حذفی را اماده سازی و بازی های هر مسابقه حذفی را اجرا میکند"""

        self.round_of_16.play_round()
        
        if show:
            self.round_of_16.display_results()
        
        round_16_winners = self.round_of_16.get_winners()

        games_quarter = []

        games_quarter.append(Match(round_16_winners[0], round_16_winners[1], True))
        games_quarter.append(Match(round_16_winners[2], round_16_winners[3], True))

        games_quarter.append(Match(round_16_winners[4], round_16_winners[5], True))
        games_quarter.append(Match(round_16_winners[6], round_16_winners[7], True))

        self.quarterfinals = KnockoutStage("1/4 Finals", games_quarter)
        
        self.quarterfinals.play_round()
        
        if show:
            self.quarterfinals.display_results()

        quarter_winner = self.quarterfinals.get_winners()

        games_semi = []

        games_semi.append(Match(quarter_winner[0], quarter_winner[1], True))
        games_semi.append(Match(quarter_winner[2], quarter_winner[3], True))

        self.semifinals = KnockoutStage("Semi Finals", games_semi)
        self.semifinals.play_round()
        
        if show:
            self.semifinals.display_results()

        semi_winner = self.semifinals.get_winners()

        game_final = []

        game_final.append(Match(semi_winner[0], semi_winner[1], True))

        self.final = KnockoutStage("Final", game_final)
        self.final.play_round()
        
        if show:
            self.final.display_results()

        final_winner = self.final.get_winners()

        self.champion = final_winner[0]
        
        if show:
            print(f"\nChampion WorldCup 2026 : 🏆 {self.champion.name} 🏆")

        return self.champion

    def run__full_simulation(self, show = True):
        """اجرای شبیه سازی کامل جام از گروه تا فینال"""
        
        
        for team in self.teams:
            team.reset_stats()
            
        self.groups.clear()
    
        self.seed_and_draw_groups()  # سید بندی تیم ها و قرار دادن هر کدام در گروه ها
        
        climbers = self.run_group_stage(show)
        self.setup_knockout_bracket(climbers)
        self.run_knockout_stage(show)
        
        return self.champion

    def most_likely_champion(self, num_simulation=1000):  # محتمل ‌ترین قهرمان
        """درصد محتمل ترین تیم ها را برای قهرمانی بعد از اجرای چندین دوره به صورت نموداری نشان میدهد"""
        
        champions = {}
        teams =[]
        darsad_n =[]
        
        for i in range(num_simulation):
            champion = self.run__full_simulation(False)

            champions[champion.name] = (
                champions.get(champion.name, 0) + 1
            )  # value = value2 + 1    if value2 is not defined in dict --> value=0

        sort_champions = sorted(champions.items(), key=lambda n: n[1], reverse=True)

        print("\n================= Darsad Ghahremani =================")
        for team, count in sort_champions:
            darsad_t = (count / num_simulation) * 100

            print(f"\n{team:<12}:{darsad_t:.1f}%")
            
        for team, count in sort_champions:
            teams.append(team)
            darsad_n.append((count / num_simulation) * 100)
            
        mpl.figure(figsize=(12, 6))                                     # arz=12  ertefa=6    cadr
        mpl.bar(teams, darsad_n)

        mpl.title("Darsad Ghahremani")
        mpl.xlabel("Teams")
        mpl.ylabel("darsad (%)")

        mpl.xticks(rotation=45)  
        mpl.tight_layout()

        mpl.show()

    def display_bracket(self): 
        """براکت  مراحل حذفی را تا قهرمان چاپ میکند"""
        
        if self.round_of_16 == None:
            print("First, run a simulation! ")
            return

        print("\n*********************Knockout Bracket*********************")


        def print_result (game):
            if game.penalty_winner is not None:
                print(
                    f"{game.team1.name:<12} {game.goal1} - {game.goal2:<6} {game.team2.name:<14} ---> Winner: {game.winner.name:<10} ---> penalty({game.penalty_team1} - {game.penalty_team2})"
                )
            else:
                print(
                f"{game.team1.name:<12} {game.goal1} - {game.goal2:<6} {game.team2.name:<14} ---> Winner: {game.winner.name}"
                )

            
        print("\n>>>>>>>>>>>> 1/8 Final <<<<<<<<<<<")
        for game in self.round_of_16.matches:
            print_result(game)

        print ("\n>>>>>>>>>>>> 1/4 Final <<<<<<<<<<<")
        for game in self.quarterfinals.matches:
            print_result(game)

        print ("\n>>>>>>>>>>>> SemiFinal <<<<<<<<<<<")
        for game in self.semifinals.matches:
            print_result(game)

        print("\n>>>>>>>>>>>>>>> Final <<<<<<<<<<<<<<")
        for game in self.final.matches:
            print_result(game)
            
        print (f"\n\nChampion: 🏆 {self.champion.name} 🏆")
        
