#===========================================
# Student : Abolfazl Salehi Mobin
# Student Number : 404130923
# Project Title : شبیه سازی جام جهانی
# تاریخ تحویل :1405/04/31
#===========================================


class KnockoutStage:
    """این کلاس بازی انجام بازی های حذفی و ذخیره برنده های هر دور وچاپ براکت حذفی را بر عهده دارد"""
    def __init__(self, round_name, matches):

        self.round_name = round_name
        self.matches = matches

    def play_round(self):
        """انجام بازی های مراحل حذفی"""
        for match in self.matches:
            match.play()

    def get_winners(self):
        """ذخیره برندگان هر بازی """
        winners = []
        for match in self.matches:
            winners.append(match.winner)
        return winners

    def display_results(self):
        """پرینت نتایج مرحله حذفی"""
        print(f"\n>>>>>>>>>>>>>>> {self.round_name} <<<<<<<<<<<<<<<")
        for match in self.matches:
            if match.penalty_winner is not None :
                print(
                    f"{match.team1.name:<12} {match.goal1} - {match.goal2:<6} {match.team2.name:<14} ---> Winner: {match.winner.name:<10} ---> penalty({match.penalty_team1} - {match.penalty_team2})"
                )
            else:
                print(
                    f"{match.team1.name:<12} {match.goal1} - {match.goal2:<6} {match.team2.name:<14} ---> Winner: {match.winner.name}"
                )

