#===========================================
# Student : Abolfazl Salehi Mobin
# Student Number : 404130923
# Project Title : شبیه سازی جام جهانی
# تاریخ تحویل :1405/04/31
#===========================================

from src.worldcup_simulator import WorldCupSimulator 

def main ():
    """ است(WorldCupSimulator) این تابع رابط بین کاربر وکلاس """
    
    world_cup= WorldCupSimulator()
    
    
    while True:
        """این حلقه برای نمایش مدارم گزینه ها اعمال شده"""
        
        print("\n=================== World Cup Simulator ===================")

        print("1) Load teams from CSV file")
        print("2) Draw group stage")
        print("3) Run group stage and display standings")
        print("4) Run full tournament and display champion")
        print("5) Run multiple simulations and show championship probabilities")
        print("6) Display knockout bracket")
        print("7) Exit")
        
        
        person= input("\nEnter your choise: ")
        
        if person == "1":
            
            world_cup.load_teams_from_csv(r"C:\Users\Asus\Desktop\Project_AP\worldcup_2026_teams.txt")
            
        elif person == "2":
            
            if not world_cup.teams :                  #اگر لیست خالیه  
                print("First, load the teams.")
                
            else:
                world_cup.seed_and_draw_groups()
                print("ghorekeshi anjam shod.")
                
        elif person == "3":
            
            if not world_cup.teams:
                print("First, load the teams !")
                
            elif not world_cup.groups :
                print("First, ghorekeshi ra anjam bedid !")
                
            else:
                world_cup.run_group_stage()
            
        elif person == "4":
            
            if not world_cup.teams :
                print("First, load the teams.")
                
            else:
                world_cup.run__full_simulation()
        
        elif person == "5":
            
            if not world_cup.teams :
                print("First, load the teams.")       
                
            else:
                while True:
                    try:
                        
                        number = int(input("\nEnter the number of simulations: "))

                        if number <= 0 :
                            print ("Your number is not valid ! :(")
                            continue
                    
                        else:
                            world_cup.most_likely_champion(number)
                            break
                        
                    except ValueError:
                        print("Please enter a valid integer!")
                        
        elif person == "6":
            
            world_cup.display_bracket()
        
        elif person == "7":
            break
        
        else :
            print("Please enter a valid option!")
            
if __name__ ==  "__main__" :
    """اگر این فایل مستقیما اجرا شد تابع را صدا بزن"""
    """نقطه شروع برنامه را مشخص میکند"""
    main()
