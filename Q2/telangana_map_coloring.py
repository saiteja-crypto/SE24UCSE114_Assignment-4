
# Telangana Map Coloring using CSP (Backtracking)

# Function to read neighboring districts from file
def read_neighbors(file):

    neighbors = {}

    with open(file, 'r') as f:
        for line in f:

            district, adj = line.strip().split(':')

            neighbors[district.strip()] = [
                x.strip() for x in adj.split(',')
            ]

    return neighbors


# Load Telangana district neighbor data
neighbors = read_neighbors('telangana_neighbors.txt')

# List of districts
districts = list(neighbors.keys())

# Available colors
colors = ['Red', 'Green', 'Blue', 'Yellow']


# Check whether assigning a color is safe
def is_safe(district, color, assignment):

    for neighbor in neighbors[district]:

        if neighbor in assignment and assignment[neighbor] == color:
            return False

    return True


# Backtracking algorithm
def backtrack(assignment):

    # Goal condition
    if len(assignment) == len(districts):
        return assignment

    # Select an unassigned district
    unassigned_district = [
        d for d in districts if d not in assignment
    ][0]

    # Try each color
    for color in colors:

        if is_safe(unassigned_district, color, assignment):

            assignment[unassigned_district] = color

            # Recursive call
            result = backtrack(assignment)

            if result:
                return result

            # Backtracking step
            del assignment[unassigned_district]

    return None


# Solve the CSP
solution = backtrack({})

# Display the solution
print("Telangana Map Coloring Solution:\n")

for district, color in solution.items():
    print(f"{district} --> {color}")