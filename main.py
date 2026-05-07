class VotingSystem:
    def __init__(self):
        self.candidates = {}
        self.votes = {}

    def add_candidate(self, name):
        self.candidates[name] = 0
        self.votes[name] = []

    def vote(self, name, voter_id):
        if name in self.candidates:
            if voter_id not in self.votes[name]:
                self.candidates[name] += 1
                self.votes[name].append(voter_id)
            else:
                print("You have already voted for this candidate")
        else:
            print("Candidate not found")

    def get_results(self):
        for candidate, votes in self.candidates.items():
            print(f"{candidate}: {votes} votes")

    def get_candidate_votes(self, name):
        if name in self.candidates:
            return self.candidates[name]
        else:
            return "Candidate not found"

    def get_voters(self, name):
        if name in self.votes:
            return self.votes[name]
        else:
            return "Candidate not found"

def main():
    system = VotingSystem()
    while True:
        print("1. Add candidate")
        print("2. Vote")
        print("3. Get results")
        print("4. Get candidate votes")
        print("5. Get voters")
        print("6. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            name = input("Enter candidate name: ")
            system.add_candidate(name)
        elif choice == "2":
            name = input("Enter candidate name: ")
            voter_id = input("Enter voter id: ")
            system.vote(name, voter_id)
        elif choice == "3":
            system.get_results()
        elif choice == "4":
            name = input("Enter candidate name: ")
            print(system.get_candidate_votes(name))
        elif choice == "5":
            name = input("Enter candidate name: ")
            print(system.get_voters(name))
        elif choice == "6":
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    main()