with open("day1input.txt") as file:
    id_dict = {}
    for line in file:
        current_id = line.strip()
        if current_id in id_dict:
            id_dict[current_id] += 1
        else:
            id_dict[current_id] = 1
            
def highest_num(dict, result_list=[]):
    if len(result_list) == 3:
        return result_list[0] * result_list[1] * result_list[2]
    
    highest_number = 0
    score_id = 0
    for i in dict:
        current_num = dict[i]
        
        if (current_num > highest_number) and (int(i) not in result_list):
            highest_number = current_num
            score_id = i
            
    result_list.append(int(score_id))
    return highest_num(id_dict, result_list)

def lowest_num(dict, result_list=[]):
    if len(result_list) == 3:
        return result_list[0] * result_list[1] * result_list[2]
    
    lowest_number = 999999999999
    score_id = 0
    for i in dict:
        current_num = dict[i]
        
        if (current_num < lowest_number) and (int(i) not in result_list):
            lowest_number = current_num
            score_id = i
            
    result_list.append(int(score_id))
    return lowest_num(id_dict, result_list)
    

if highest_num(id_dict) == 134626765 and lowest_num(id_dict) == 220355787:
    print("+100 puppy points")
else:
    print("You are getting put down at the earliest interval")