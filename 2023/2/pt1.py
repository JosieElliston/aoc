import os

color_max = {
    'red': 12,
    'green': 13,
    'blue': 14,
}


def is_valid(game_data: str) -> bool:
    for hand in game_data.split('; '):
        for num_color in hand.split(', '):
            num, color = num_color.split(' ')
            if int(num) > color_max[color]:
                return False
    return True


with open(os.path.dirname(__file__) + '/data.txt', 'r') as f:
    s = 0
    for line in f.read().splitlines():
        game_name, game_data = line.split(': ')
        if is_valid(game_data):
            s += int(game_name.split(' ')[1])
    print(s)
