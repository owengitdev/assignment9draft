class Person:
    '''
    A class representing a person in a social network.
    Attributes:
        name (str): The name of the person.
        friends (list): A list of friends (Person objects).
    Methods:
        add_friend(friend): Adds a friend to the person's friend list.
   '''
    
    def __init__(self,name):
        self.name = name
        self.friends = []

    def add_friend(self, other_friend):

        if other_friends.append(other_friend)

class SocialNetwork:
    '''
    A class representing a social network.
    Attributes:
        people (dict): A dictionary mapping names to Person objects.
    Methods:
        add_person(name): Adds a new person to the network.
        add_friendship(person1_name, person2_name): Creates a friendship between two people.
        print_network(): Prints the names of all people and their friends.
    '''
    
    def __init__(self):
        self.people = {}

    def add_person(self, name):

        if name not in self.people:
            self.people[name] = Person(name)


    def add_friendship(self, person1_name, person2_name):

        if person1_name in self.people and person2_name in self.people:
            
            person1_name = self.people[person1_name]
            person2_name = self.people[person2_name]

            person1_name.add_friendship(person1_name)
            person2_name.add_friendship(person2_name)
            
        else:
            print(f"Error: One or Both Names don't exist!")

    def print_network(self):

        person1_name = list(self.people.keys())
        person2_name = list(self.people.keys())

        for i, person1_name in enumerate(person1_name):
            friendships = []

            for j, connected in enumerate(self.people[i]):
                if connected == 1:
                    friendships.append(person2_name[j])

                connected_friends = ", ".join(friendships)
                print(f"{person1_name} connects to: {connected_friends}")


# Test your code here

network = SocialNetwork()

alex = Person("Alex")
jordan = Person("Jordan")

print(alex.friends)
alex.add_friend(jordan)
print(alex.friends[0].name)


network.print_network()
   



