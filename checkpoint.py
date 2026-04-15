# =========================
# Problem 1: Distinct Sum
# =========================

def distinct_sum(set1, set2):
    total = 0

    # elements in set1 not in set2
    for x in set1:
        if x not in set2:
            total += x

    # elements in set2 not in set1
    for x in set2:
        if x not in set1:
            total += x

    return total


# =========================
# Problem 2: Dot Product
# =========================

def dot_product(v1, v2):
    ps = 0
    for i in range(len(v1)):
        ps += v1[i] * v2[i]
    return ps


def check_orthogonal(vectors):
    # vectors = list of (v1, v2) pairs
    results = []

    for v1, v2 in vectors:
        ps = dot_product(v1, v2)

        if ps == 0:
            results.append("Orthogonal")
        else:
            results.append("Not Orthogonal")

    return results


# =========================
# Example Run
# =========================

if __name__ == "__main__":
    set1 = [3, 1, 7, 9]
    set2 = [2, 4, 1, 9, 3]

    print("Distinct Sum:", distinct_sum(set1, set2))

    vectors = [
        ([1, 0], [0, 1]),
        ([2, 3], [4, 5])
    ]

    print(check_orthogonal(vectors))