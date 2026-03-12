from collections import defaultdict, deque
class SocialNetwork:

    def __init__(self):
        self.graph = defaultdict(set)

    def add_user(self, user):
        if user not in self.graph:
            self.graph[user] = set()
            print(f"{user} added successfully")
        else:
            print("User already exists")

    def add_friendship(self, user1, user2):
        if user1 in self.graph and user2 in self.graph:
            self.graph[user1].add(user2)
            self.graph[user2].add(user1)
            print(f"{user1} and {user2} are now friends")
        else:
            print("Both users must exist")

    def mutual_friends(self, user1, user2):
        if user1 in self.graph and user2 in self.graph:
            mutual = self.graph[user1].intersection(self.graph[user2])
            print("Mutual Friends:", list(mutual))
        else:
            print("User not found")

    def shortest_path(self, start, end):
        visited = set()
        queue = deque([(start, [start])])

        while queue:
            current, path = queue.popleft()

            if current == end:
                print("Shortest Path:", " -> ".join(path))
                return

            for friend in self.graph[current]:
                if friend not in visited:
                    visited.add(friend)
                    queue.append((friend, path + [friend]))

        print("No connection found")

    def recommend_friends(self, user):
        if user not in self.graph:
            print("User not found")
            return

        recommendations = set()

        for friend in self.graph[user]:
            for friend_of_friend in self.graph[friend]:
                if friend_of_friend != user and friend_of_friend not in self.graph[user]:
                    recommendations.add(friend_of_friend)

        print("Friend Recommendations:", list(recommendations))
sn = SocialNetwork()

while True:

    print("\n1. Add User")
    print("2. Add Friendship")
    print("3. Mutual Friends")
    print("4. Shortest Connection Path")
    print("5. Friend Recommendations")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        user = input("Enter user name: ")
        sn.add_user(user)

    elif choice == "2":
        u1 = input("Enter first user: ")
        u2 = input("Enter second user: ")
        sn.add_friendship(u1, u2)

    elif choice == "3":
        u1 = input("Enter first user: ")
        u2 = input("Enter second user: ")
        sn.mutual_friends(u1, u2)

    elif choice == "4":
        start = input("Start user: ")
        end = input("End user: ")
        sn.shortest_path(start, end)

    elif choice == "5":
        user = input("Enter user: ")
        sn.recommend_friends(user)

    elif choice == "6":
        print("Exiting Social Network")
        break

    else:
        print("Invalid choice")