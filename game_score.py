name = input("Enter player name: ")
num_of_games = int(input("Total number of games played by the player: "))
score = int(input("Total score of the player: "))
average = score / num_of_games
print(f"Player: {name}")
print(f"Games Played: {num_of_games}")
print(f"Total Score: {score}")
print(f"Average Score: {average}")
