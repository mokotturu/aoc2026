from collections import Counter

import numpy as np


def main(file):
    lines = file.read().splitlines()
    ids = [int(id) for id in lines]
    counts = Counter(ids)
    least_common = counts.most_common()[-3:]
    least_common_ids = [i for i, _ in least_common]
    print(np.prod(least_common_ids))
