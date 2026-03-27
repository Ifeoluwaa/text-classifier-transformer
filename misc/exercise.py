racers = [{"name": "Mario", "finish": 1, "items": ["banana", "green shell"]},
          {"name" : "Luigi", "finish": 2, "items": ["red shell"]},
          {"name" : "Peach", "finish": 1, "items": ["star", "green shell"]},
          {"name" : "Toad", "finish": 3, "items": ["banana"]},
    
]
#Day 1
#print all racers
for i in racers:
    print(i["name"])
#Print only winners
def get_winners(racers):
    winners_list = []
    for item in racers:
        if item["finish"] == 1:
            winners_list.append(item["name"])
    return winners_list
            
print(get_winners(racers))  


#Day 2
#Analyse winning items
def best_items(racers):
    item_count = {}
    for i in racers:
        if i["finish"] == 1:
            for item in i["items"]:
                if item in item_count:
                    item_count[item] += 1
                else:
                    item_count[item] = 1
                
    return item_count

    

print(best_items(racers))
            

#Day 3
#Find the top winner

def top_winner(racers):
    winners = []
    for racer in racers:
        if racer["finish"] == 1:
            winners.append(racer["name"])
    return winners

print(top_winner(racers))


def most_common_item(racers):
    common_item = {}
    
    for racer in racers:
        if racer["finish"] == 1:
            for item in racer["items"]:
                if item in common_item:
                    common_item[item] += 1
                else:
                    common_item[item] = 1
    return common_item

print(most_common_item(racers))

def item_usage_per_player(racers):
    count = {}
    for racer in racers:
        count[racer["name"]] = len(racer["items"])
    return count   

print(item_usage_per_player(racers))


#Day 4
#Build a Mini AI Insight Engine
def generate_insights(racers):
    item_count = {}
    winners = []
    for racer in racers:
        if racer["finish"] == 1:
            winners.append(racer["name"])
            for item in racer["items"]:
               item_count[item] = item_count.get(item, 0) + 1
               
    best_item = max(item_count, key =item_count.get)
    
    print("AI Insight:")
    print(f"players using {best_item} win more often")
    print(f"Winners: {', '.join(winners)}") 
    
generate_insights(racers)

#SET 2 - Question 1
#Print names of the racers who used banana
def racers_who_used_banana(racers):
    names = []
    for racer in racers:
        if "banana" in racer["items"]:
            names.append(racer["name"])
    return names

print(racers_who_used_banana(racers))

#Question 2
#Count how many racers finished in each position
def count_how_many_position(racers):
    count_position = {}
    for racer in racers:
        position = racer["finish"]
        count_position[position] = count_position.get(position, 0) + 1
    print(f"1st place: {count_position.get(1, 0)}")
    print(f"2nd place: {count_position.get(2, 0)}")
    print(f"3rd place: {count_position.get(3, 0)}")
            
print(count_how_many_position(racers))

#Question 3
#Return all players who used more than one item

def players_more_than_1item(racers):
    player_names = []
    for racer in racers:
        if len(racer["items"]) > 1:
            player_names.append(racer["name"])
    return player_names

print(players_more_than_1item(racers))

#Question 4
#Find the racer who used the least number of items
def racer_who_used_least_items(racers):
    least_racer = racers[0]
    
    for racer in racers:
        if len(racer["items"]) < len((least_racer["items"])):
            least_racer = racer
    return least_racer["name"]
        
print(racer_who_used_least_items(racers))


#Question 5
#Find all items used in the race(no duplicates)

def all_items_in_the_race(racers):
    item_names = set()
    for racer in racers:
        for item in racer["items"]:
            item_names.add(item)
        
    return item_names

items = all_items_in_the_race(racers)
print(", ".join(items))

 #Question 6
 #Count how many times each item was used overall(not just winners)
 
def num_of_times_items_used(racers):
    num_of_times_for_items = {}
    for racer in racers:
        for item in racer["items"]:
            num_of_times_for_items[item] = num_of_times_for_items.get(item, 0) + 1
    return num_of_times_for_items
print(num_of_times_items_used(racers))


#Question 7
# Which racer used the most unique items?
def most_unique_item(racers):
    max_unique_count = 0
    unique_racer = ""
    
    for racer in racers:
        unique_items = set(racer["items"])
        if len(unique_items) > max_unique_count:
            max_unique_count = len(unique_items)
            unique_racer = racer["name"]
            
    return unique_racer

print(most_unique_item(racers))


#Question 8
#Detect if any item was used only by winners

def item_only_used_by_winners(racers):
    winner_items = set()
    non_winner_items = set()
    for racer in racers:
        if racer["finish"] == 1:
            for item in racer["items"]:
                winner_items.add(item)
        else:
            for item in racer["items"]:
                non_winner_items.add(item)
    return winner_items - non_winner_items

print(item_only_used_by_winners(racers))


#Question 9
#Find the winning strategy
def winning_strategy(racers):
    all_items = {}
    
    for racer in racers:
        if racer["finish"] == 1:
            for item in racer["items"]:
                all_items[item] = all_items.get(item, 0) + 1
    
    best_item = ""  
    highest_count = 0         
    for item in all_items:
        if all_items[item] > highest_count:
            highest_count = all_items[item]
            best_item = item
    return best_item

print(winning_strategy(racers))
               
            
"""def winning_strategy(racers):
    all_items = {}
    highest_count = 0 
    best_item = "" 
    for racer in racers:
        if racer["finish"] == 1:
            for item in racer["items"]:
                all_items[item] = all_items.get(item, 0) + 1
                for i in all_items:
                    if all_items[i] > highest_count:
                        highest_count = all_items[i]
                        best_item = i
    
    return best_item

print(winning_strategy(racers))"""        



#Question 10
#Generate a summary report automatically
#Total racers = 4, total winners = 2, most ussed item = banana, winning item = green shell

def summary_report(racers):
    total_racers = len(racers)
    total_winners = 0
    
    most_used_item_count= {}
    winning_item_count = {}
    
    for racer in racers:
        if racer["finish"] == 1:
            total_winners += 1
        
        for item in racer["items"]:
            most_used_item_count[item] = most_used_item_count.get(item, 0) + 1
            
            if racer["finish"] == 1:
                winning_item_count[item] = winning_item_count.get(item, 0) + 1
            
    most_used_item = max(most_used_item_count, key=most_used_item_count.get)
    winning_item = max(winning_item_count, key=winning_item_count.get)
                
    return {
        "Total racers": total_racers,
        "Total winners": total_winners,
        "Most used item": most_used_item,
        "Winning item": winning_item
    }
print(summary_report(racers))
    
        
#Question 11
#Predict the next winner based on: num of items used, type of items used

def next_winner(racers):
    num_item_used_count = {}
    
    for racer in racers:
        if racer["finish"] == 1:
            for item in racer["items"]:
                num_item_used_count[item] = num_item_used_count.get(item, 0) + 1
            
    best_item = max(num_item_used_count, key=num_item_used_count.get)

    scores = {}
    for racer in racers:
        score = 0
        
        if best_item in racer["items"]:
            score += 2
            
        if len(racer["items"]) > 1:
            score += 1
            
        scores[racer["name"]] = score
        
    highest_score = max(scores.values())
    predicted_winners = []
    
    for name, score in scores.items():
        if score == highest_score:
            predicted_winners.append(name)
            
    return predicted_winners
print(next_winner(racers))  


#Question 12
#Rank racers based on: finish position, number of items and item effectiveness

def racers_ranking(racers):
    winning_items_count = {}
    
    for racer in racers:
        if racer["finish"] == 1:
            for item in racer["items"]:
                winning_items_count[item] = winning_items_count.get(item, 0) + 1
                
    best_items = max(winning_items_count, key=winning_items_count.get)
    
    scores = {}
    for racer in racers:
        score = 0
        if racer["finish"] == 1:
            score += 3
        elif racer["finish"] == 2:
            score += 2
        else:
            score += 1
            
        if len(racer["items"]) > 1:
            score += 1
            
        if best_items in racer["items"]:
            score += 2
            
        scores[racer["name"]] = score
        
    ranked_racers = sorted(scores, key=scores.get, reverse=True)
    
    return ranked_racers

print(racers_ranking(racers))

#Return all racers who used "banana".
def racers_using_banana(racers):
    racers_using_bananas = []
    
    for racer in racers:
        for item in racer["items"]:
            if item == "banana":
                racers_using_bananas.append(racer["name"])
    return racers_using_bananas
    
print(racers_using_banana(racers))


#Count how many racers finished in each position.
def finish_position_counts(racers):
    position_counts = {}
    
    for racer in racers:
        position = racer["finish"]
        position_counts[position] = position_counts.get(position, 0) + 1
    return position_counts

print(finish_position_counts(racers))


#Find the racer who used the most items.
def racer_with_most_items(racers):
    max_items = 0
    best_racer = ""
    
    for racer in racers:
        item_count = len(racer["items"])
        
        if item_count > max_items:
            max_items = item_count
            best_racer = racer["name"]
    
    return best_racer
                
print(racer_with_most_items(racers))

#Find all items used by winners (no duplicates).

def winner_items(racers):
    items = set()
    
    for racer in racers:
        if racer["finish"] ==1:
            for item in racer["items"]:
                items.add(item)
    return items

print(winner_items(racers))


# Return a dictionary showing how many items each racer used.

def items_per_racer(racers):
    item_per_racer= {}
    
    for racer in racers:
        item_per_racer[racer["name"]] = len(racer["items"])
                   
    return item_per_racer

print(items_per_racer(racers))   

#Most_common_item

def most_common_item(racers):
    common_item = {}

    for racer in racers:
        for item in racer["items"]:
            if item in common_item:
                common_item[item] += 1
            else:
                common_item[item] = 1

    return max(common_item, key=common_item.get)


print(most_common_item(racers))  