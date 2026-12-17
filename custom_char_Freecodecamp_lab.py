# Variables to track of stats bar later in the code
full_dot = '●'
empty_dot = '○'
def create_character(name, strength, intelligence, charisma):
    stats = {"STR": strength, 'INT': intelligence,'CHA': charisma}
    if not isinstance(name, str):
        return 'The character name should be a string'
    elif name == "":
        return 'The character should have a name'
    elif len(name) > 10:
        return 'The character name is too long'
    elif " " in name:
        return 'The character name should not contain spaces'
        #This line checks if all value type in stats is intger 
    elif not all(isinstance(stat, int) for stat in stats.values()):
        return 'All stats should be integers'
    elif not all(stat > 0 for stat in stats.values()):
        return 'All stats should be no less than 1'
    elif any(stat > 4 for stat in stats.values()):
        return 'All stats should be no more than 4'
        
        #line checks if all the sum of arguments make upto 7
        
    elif not sum(stats.values()) == 7:
        return 'The character should start with 7 points'
    else:
        character_string = name
        
        #loops through each key-value and return the stat bar of each
        
    for key in ['STR', 'INT', 'CHA']:
        stat = stats[key]
        character_string += f'\n{key} {full_dot*stat}{empty_dot*(10-stat)}'

    return character_string



print(create_character("BroStick", 2, 4, 2))
    

