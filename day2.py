# /// Part 1 ///
waypoints = ["r", "o", "y", "g", "b", "v"]

# Get the route string
with open("day2input.txt") as file:
    route = file.readline().strip()

def traversal(path):
    current_node = 0
    total_distance = 0
    
    for i in path:
        # r to r is 6, not 0, so we move once already
        current_node = (current_node + 1) % 6 
        total_distance += 1

        while waypoints[current_node] != i:
            current_node = (current_node + 1) % 6
            total_distance += 1

    return total_distance

print(traversal(route))


# /// Part 2 ///
optimized_order =["r","v","b","g","y","o"]

def rearrange_path(path):
    
    # Make the route dictionary
    route_dict = {}
    for i in path:
        if i in route_dict:
            route_dict[i] += 1
        if i not in route_dict:
            route_dict[i] = 1
    
    #use optimized_order list to make a new path
    new_path = ""
    for i in optimized_order:
        if i in route_dict:
            for _ in range(route_dict[i]):
                new_path += i
    return new_path


optimal_path = rearrange_path(route)
print(traversal(optimal_path))