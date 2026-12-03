from collections import Counter

waypoints = 'roygbv'
pattern = 'vvbbyobvroovbrvbyvrbbovobrybvbrvoyorrvbrvroybyoyyvyvrooyoyrobrrrboyvorybybyvbobyoyyvboybbrrobvboyorrovyyobrybovbovrvbvbvvbboyrbvyrbvvoybybvbrobyvvrvovooyyboovybbvyrbovrvyvvbvvvvbrboborvrbbvvbybovoryoboobyvvyvbvryyoooorbovbovorbrbrybrovbrbbyvrbbvbbyvboororrbobbyororryrovbobbovobyroybryvvybbbrybvobyvoyyrrbrvbroovryoybroybvybbbbryvoborbvbboovboovrrvvbbyorbboyvroorobyobyovyrboboyvbvyrvroyyvyvvovrvvvbbvbbbbvbobvvrbroyooryobvoyvyovroyybvyyyoovvborbobyrorrbrryvyyyvovvvyvbbyrrvoybobyrobobbobvyovvryvvbbobrrbrbyybooorbboybbrryvvrbbbovyyvvbboobbrvrvobvyvvvrvbrrvvyobyvvrbboyoobobyvyybvoyoobrbvbrrvrbrvbyyyyvrrbyovovvbobyoobvoyrryrryorvrvvbboboyyvobrvybvovovbryyyoobrvrybbryrrbrorvvrvoorbboyooyrvboyooooyoyrorboybbbbbbyvvrrrovbyybvryoryovvvrbbbbrbrryooryryobvbvvvybbbbrrrrbbooobrbyobybbboyoryrvobryboyvbryorrbryoyrrvoyyvbvoyvbvyoyvrbooorvbryoooorvrobobbbrybyvyovvoyyyvoboybyorrooyyvvvobyoybovvborrvyvvbbyvybryooobyvyobbyrbv'
positions = {color: index for index, color in enumerate(waypoints)}


def distance_to(color, position):
    return (positions[color] - position) % len(waypoints) or len(waypoints)

part1_position = 0
part1_total = 0
for color in pattern:
    part1_total += distance_to(color, part1_position)
    part1_position = positions[color]

print(f'Part 1: {part1_total}')

remaining = Counter(pattern)
position = 0
part2_total = 0

for _ in pattern:
    next_color = max(
        (color for color in waypoints if remaining[color]),
        key=lambda color: distance_to(color, position),
    )
    part2_total += distance_to(next_color, position)
    position = positions[next_color]
    remaining[next_color] -= 1

print(f'Part 2: {part2_total}')