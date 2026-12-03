from functools import cache


def main(file):
    program = list(file.read().splitlines()[0])

    waypoints = list("roygbv")
    N = len(waypoints)

    @cache
    def _distance(_start_color, _end_color):
        # returns (dist, new_start_pos)
        _start_pos = waypoints.index(_start_color)
        _end_pos = waypoints.index(_end_color)
        if _start_pos == _end_pos:
            return N, _end_pos
        return (_end_pos - _start_pos) % N, _end_pos

    total_dist = 0
    start_color = "r"
    start_pos = 0
    while len(program) != 0:
        distances = [
            (i, _distance(start_color, instruction))
            for i, instruction in enumerate(program)
        ]
        idx_to_pop, (dist, new_start_pos) = sorted(
            distances, reverse=True, key=lambda x: x[1][0]
        )[0]
        # print(f"{idx_to_pop=}, {dist=}, {new_start_pos=}")
        total_dist += dist
        program.pop(idx_to_pop)
        start_pos = new_start_pos
        start_color = waypoints[start_pos]

    print(total_dist)
