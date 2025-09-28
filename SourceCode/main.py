# List of letters and their point values
letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
           "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
points  = [1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 4, 1, 3, 10, 1, 1, 1, 1,
           4, 4, 8, 4, 10]

# Combine letters and points into a dictionary
zipped = zip(letters, points)
letter_to_points = {key: value for key, value in zipped}

# Add a blank space which contain 0 points
letter_to_points[" "] = 0

# Add lowercase letters so scoring works for both upper and lowercase input
for l in letters:
    letter_to_points[l.lower()] = letter_to_points.get(l, 0)

print(letter_to_points)   # Optional

# Function to calculate total points of a word
def score_word(word):
    point_total = 0
    for i in word:                               
        point_total += letter_to_points.get(i, 0)  
    return point_total

print(score_word("Brownie"))  # Test

# Players and their words
player_to_words = {
    'player1'    : ["Blue", "Tennis", "Exit"],
    'wordNerd'   : ["EARTH", "EYES", "MACHINE"],
    'Lexi Con'   : ["ERASER", "BELLY", "HUSKY"],
    'Prof Reader': ["ZAP", "COMA", "PERIOD"]
}


player_to_points = {}

# Calculate and store each player's total score
for players, words in player_to_words.items():
    player_points = 0
    for word in words:
        player_points += score_word(word)
    player_to_points.update({players: player_points})

print(player_to_points)   # Shows points for all players

# Add a new word for a player
def play_word(player, word):
    if player in player_to_words:
        player_to_words[player].append(word.upper())
    else:
        # if the player is new, create a list with this word
        player_to_words[player] = [word.upper()]
    return player_to_words
