import random

def save_game(hero_won, short_name=None, num_stars=None):
    if hero_won:
        with open("save.txt", "a") as save_file:
            save_file.write(f"Hero {short_name} has killed a monster and gained {num_stars} stars.\n")
    else:
        with open("save.txt", "a") as save_file:
            save_file.write("Monster has killed the hero previously\n")


def load_last_game():
    try:
        with open("save.txt", "r") as file:
            lines = file.readlines()
            if not lines:
                print("No previous game found.")
                return 0, 0
            last_line = lines[-1].strip()
            print(f"Last game loaded: {last_line}")
            if last_line.startswith("Hero"):
                stars = int(last_line.split()[-2])
                hero_bonus = 0
                monster_bonus = 1 if stars > 3 else 0
            elif last_line.startswith("Monster"):
                hero_bonus = 1
                monster_bonus = 0
            else:
                hero_bonus = 0
                monster_bonus = 0
            return hero_bonus, monster_bonus
    except FileNotFoundError:
        print("No save file found. Starting fresh.")
        return 0, 0


def use_loot(belt, health_points):
    good_loot_options = ["Health Potion", "Leather Boots"]
    bad_loot_options = ["Poison Potion"]

    print("    |    !!You see a monster in the distance! So you quickly use your first item:")
    first_item = belt.pop(0)
    if first_item in good_loot_options:
        health_points = min(20, (health_points + 2))
        print("    |    You used " + first_item + " to up your health to " + str(health_points))
    elif first_item in bad_loot_options:
        health_points = max(0, (health_points - 2))
        print("    |    You used " + first_item + " to hurt your health to " + str(health_points))
    else:
        print("    |    You used " + first_item + " but it's not helpful")
    return belt, health_points


def collect_loot(loot_options, belt):
    ascii_image3 = """
                      @@@ @@                
             *# ,        @              
           @           @                
                @@@@@@@@                
               @   @ @% @*              
            @     @   ,    &@          
          @                   @        
         @                     @       
        @                       @      
        @                       @      
        @*                     @       
          @                  @@        
              @@@@@@@@@@@@         
              """
    print(ascii_image3)
    loot_roll = random.choice(range(1, len(loot_options) + 1))
    loot = loot_options.pop(loot_roll - 1)
    belt.append(loot)
    print("    |    Your belt: ", belt)
    return loot_options, belt


def hero_attacks(combat_strength, m_health_points):
    ascii_image = """
                                @@   @@ 
                                @    @  
                                @   @   
               @@@@@@          @@  @    
            @@       @@        @ @@     
           @%         @     @@@ @       
            @        @@     @@@@@     
               @@@@@        @@       
               @    @@@@                
          @@@ @@                        
       @@     @                         
   @@*       @                          
   @        @@                          
           @@                                                    
         @   @@@@@@@                    
        @            @                  
      @              @                  

  """
    print(ascii_image)
    print("    |    Player's weapon (" + str(combat_strength) + ") ---> Monster (" + str(m_health_points) + ")")
    if combat_strength >= m_health_points:
        m_health_points = 0
        print("    |    You have killed the monster")
    else:
        m_health_points -= combat_strength
        print("    |    You have reduced the monster's health to: " + str(m_health_points))
    return m_health_points


def monster_attacks(m_combat_strength, health_points):
    ascii_image2 = """                                                                 
           @@@@ @                           
      (     @*&@  ,                         
    @               %                       
     &#(@(@%@@@@@*   /                      
      @@@@@.                                
               @       /                   
                %         @                 
            ,(@(*/           %              
               @ (  .@#                 @  
                          @           .@@. @
                   @         ,              
                      @       @ .@         
                             @              
                          *(*  *      
             """
    print(ascii_image2)
    print("    |    Monster's Claw (" + str(m_combat_strength) + ") ---> Player (" + str(health_points) + ")")
    if m_combat_strength >= health_points:
        health_points = 0
        print("    |    Player is dead")
    else:
        health_points -= m_combat_strength
        print("    |    The monster has reduced Player's health to: " + str(health_points))
    return health_points


def inception_dream(num_dream_lvls):
    while True:
        try:
            num_dream_lvls = int(num_dream_lvls)
            if num_dream_lvls < 0 or num_dream_lvls > 3:
                raise ValueError
            break
        except ValueError:
            num_dream_lvls = input("Invalid input. How many dream levels do you want to go down? (Enter a number 0-3)")

    if num_dream_lvls == 1:
        print("    |    You are in the deepest dream level now")
        print("    |", end="    ")
        input("Start to go back to real life? (Press Enter)")
        print("    |    You start to regress back through your dreams to real life.")
        return 2
    else:
        return 1 + inception_dream(num_dream_lvls - 1)
