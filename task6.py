def greedy_algorithm(items, budget):
    """
    Selects food items using greedy algorithm (maximizes calories/cost ratio)

    Parameters:
        items(dict): Dictionary with food items {name: {cost, calories}}
        budget(int): Maximum budget available

    Returns:
        list: List of selected food item names.
    """
    # validation of input data
    if not items or budget <= 0:
        return []
    
    # calculate calories/cost ratio for each item
    items_with_ratio = []
    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        items_with_ratio.append({
            "name": name,
            "cost": data["cost"],
            "calories": data["calories"],
            "ratio": ratio
        })
    
    # sort by ratio (descending) - greedy choice
    items_with_ratio.sort(key=lambda x: x["ratio"], reverse=True)
    
    selected_items = []
    remaining_budget = budget
    
    # greedily select items with best ratio
    for item in items_with_ratio:
        if item["cost"] <= remaining_budget:
            selected_items.append(item["name"])
            remaining_budget -= item["cost"]
    
    # return selected items
    return selected_items


def dynamic_programming(items, budget):
    """
    Selects food items using dynamic programming (optimal solution)

    Parameters:
        items(dict): Dictionary with food items {name: {cost, calories}}
        budget(int): Maximum budget available

    Returns:
        list: List of selected food item names (optimal solution).
    """
    # validation of input data
    if not items or budget <= 0:
        return []
    
    # convert dict to list for easier indexing
    items_list = [(name, data["cost"], data["calories"]) for name, data in items.items()]
    n = len(items_list)
    
    # create DP table: dp[i][w] = max calories using first i items with budget w
    dp = [[0] * (budget + 1) for _ in range(n + 1)]
    
    # fill DP table
    for i in range(1, n + 1):
        name, cost, calories = items_list[i - 1]
        for w in range(budget + 1):
            # don't take item i
            dp[i][w] = dp[i - 1][w]
            # take item i (if affordable)
            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost] + calories)
    
    # backtrack to find selected items
    selected_items = []
    w = budget
    
    for i in range(n, 0, -1):
        # if value changed, item was included
        if dp[i][w] != dp[i - 1][w]:
            name, cost, calories = items_list[i - 1]
            selected_items.append(name)
            w -= cost
    
    # return selected items
    return selected_items


def calculate_totals(items, selected):
    """
    Calculates total cost and calories for selected items

    Parameters:
        items(dict): Dictionary with food items
        selected(list): List of selected item names

    Returns:
        tuple: (total_cost, total_calories).
    """
    total_cost = sum(items[name]["cost"] for name in selected)
    total_calories = sum(items[name]["calories"] for name in selected)
    return total_cost, total_calories


def print_results(items, budget, greedy_result, dp_result):
    """
    Prints comparison of greedy and DP results

    Parameters:
        items(dict): Dictionary with food items
        budget(int): Budget limit
        greedy_result(list): Items selected by greedy algorithm
        dp_result(list): Items selected by dynamic programming
    """
    print("=" * 60)
    print("ВИБІР ЇЖІ: ЖАДІБНИЙ АЛГОРИТМ vs ДИНАМІЧНЕ ПРОГРАМУВАННЯ")
    print("=" * 60)
    
    print(f"\nБюджет: {budget} грн")
    
    print("\n" + "-" * 60)
    print("МЕНЮ:")
    print("-" * 60)
    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        print(f"  {name:12} | вартість: {data['cost']:3} грн | "
              f"калорії: {data['calories']:3} | ratio: {ratio:.2f}")
    
    # greedy results
    print("\n" + "-" * 60)
    print("ЖАДІБНИЙ АЛГОРИТМ (вибір за співвідношенням калорій/вартість):")
    print("-" * 60)
    greedy_cost, greedy_cal = calculate_totals(items, greedy_result)
    print(f"  Вибрані страви: {', '.join(greedy_result)}")
    print(f"  Загальна вартість: {greedy_cost} грн")
    print(f"  Загальні калорії: {greedy_cal}")
    
    # DP results
    print("\n" + "-" * 60)
    print("ДИНАМІЧНЕ ПРОГРАМУВАННЯ (оптимальний вибір):")
    print("-" * 60)
    dp_cost, dp_cal = calculate_totals(items, dp_result)
    print(f"  Вибрані страви: {', '.join(dp_result)}")
    print(f"  Загальна вартість: {dp_cost} грн")
    print(f"  Загальні калорії: {dp_cal}")
    
    # comparison
    print("\n" + "-" * 60)
    print("ПОРІВНЯННЯ:")
    print("-" * 60)
    if greedy_cal == dp_cal:
        print("  ✅ Обидва алгоритми дали однаковий результат!")
    else:
        diff = dp_cal - greedy_cal
        print(f"  ⚠️  Динамічне програмування краще на {diff} калорій")
        print(f"      Жадібний: {greedy_cal} калорій")
        print(f"      ДП:       {dp_cal} калорій")
    print("=" * 60)


if __name__ == "__main__":
    # define food items
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }
    
    # set budget
    BUDGET = 75
    
    # run greedy algorithm
    greedy_result = greedy_algorithm(items, BUDGET)
    
    # run dynamic programming
    dp_result = dynamic_programming(items, BUDGET)
    
    # print comparison
    print_results(items, BUDGET, greedy_result, dp_result)