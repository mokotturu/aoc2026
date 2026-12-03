from collections import Counter

import numpy as np


def main(file):
    lines = file.read().splitlines()
    ids = [int(id) for id in lines]
    counts = Counter(ids)
    most_common = counts.most_common(3)
    most_common_ids = [i for i, _ in most_common]
    print(np.prod(most_common_ids))
