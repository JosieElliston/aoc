import os

with open(os.path.dirname(__file__) + '/data.txt', 'r') as f:
    s = 0
    for line in f.read().splitlines():
        game_name, game_data = line.split(': ')
        min_color = {
            'red': 0,
            'green': 0,
            'blue': 0,
        }
        for hand in game_data.split('; '):
            for num_color in hand.split(', '):
                num, color = num_color.split(' ')
                min_color[color] = max(min_color[color], int(num))
        s += min_color['red'] * min_color['green'] * min_color['blue']
    print(s)
