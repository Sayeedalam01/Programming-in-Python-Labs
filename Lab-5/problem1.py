def display_resources(resources):
    if len(resources) == 0:
        print("There is no resources.")
        return
    for resource in resources:
        print("ID:", resource[0],
              "\nName:", resource[1],
              "\nCategory:", resource[2],
              "\nAvailable quantity:", resource[3], "\n")

def search_by_category(resources, category):
    if len(resources) == 0:
        print("There is no resources.")
        return
    found = False
    for resource in resources:
        if resource[2] == category:
            print("ID:", resource[0],
              "\nName:", resource[1],
              "\nCategory:", resource[2],
              "\nAvailable quantity:", resource[3], "\n")
            found = True
    if not found:
        print("No resources found in category:", category)

def find_unavailable(resources):
    if len(resources) == 0:
        print("No resources to check.")
        return
    found = False
    for resource in resources:
        if resource[3] <= 0:
            print(resource[1], "is Unavailable.")
            found = True
    if not found:
        print("All resources are available.")

resources = [
    [101, "Laptop", "Electronics", 8],
    [102, "Projector", "Electronics", 0],
    [103, "Whiteboard", "Classroom", 5],
    [104, "Microphone", "Audio", 3],
    [105, "Camera", "Electronics", 2]
]

display_resources(resources)
search_by_category(resources, "Electronics")
find_unavailable(resources)