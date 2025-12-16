import itertools


def optimize_menu(foods, target_kcal, max_items=6):
    best_set = None
    best_diff = 10**9

    foods = foods[:20]

    for r in range(3, max_items + 1):
        for combo in itertools.combinations(foods, r):
            kcal = sum(f["kcal"] for f in combo)
            diff = abs(target_kcal - kcal)

            if diff < best_diff:
                best_diff = diff
                best_set = combo

    return list(best_set) if best_set else []
