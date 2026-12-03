def main(file):
    waypoints = list("roygbv")
    program = list(file.read().splitlines()[0])

    N = len(waypoints)
    total_dist = 0
    start = 0
    for instruction in program:
        end = waypoints.index(instruction)
        if waypoints[start] == instruction:
            dist = N
        else:
            dist = (end - start) % N
        # print(f"{start=}, {end=}, {dist=}")
        total_dist += dist
        start = end

    print(total_dist)
