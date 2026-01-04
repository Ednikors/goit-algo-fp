import random
import matplotlib.pyplot as plt


def roll_dice():
    """
    Simulates rolling two dice

    Returns:
        int: Sum of two dice (2-12).
    """
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    return die1 + die2


def monte_carlo_dice(num_rolls):
    """
    Simulates large number of dice rolls using Monte Carlo method

    Parameters:
        num_rolls(int): Number of dice rolls to simulate

    Returns:
        dict: Dictionary with sums (2-12) and their probabilities.
    """
    # validation of input data
    if num_rolls <= 0:
        return {}
    
    # initialize counters for each possible sum (2-12)
    sum_counts = {i: 0 for i in range(2, 13)}
    
    # simulate dice rolls
    for _ in range(num_rolls):
        dice_sum = roll_dice()
        sum_counts[dice_sum] += 1
    
    # calculate probabilities
    probabilities = {}
    for dice_sum, count in sum_counts.items():
        probabilities[dice_sum] = (count / num_rolls) * 100
    
    # return results
    return probabilities


def get_analytical_probabilities():
    """
    Returns analytical (theoretical) probabilities for dice sums

    Returns:
        dict: Dictionary with sums and their theoretical probabilities.
    """
    # number of ways to get each sum out of 36 total combinations
    ways = {
        2: 1,   # (1,1)
        3: 2,   # (1,2), (2,1)
        4: 3,   # (1,3), (2,2), (3,1)
        5: 4,   # (1,4), (2,3), (3,2), (4,1)
        6: 5,   # (1,5), (2,4), (3,3), (4,2), (5,1)
        7: 6,   # (1,6), (2,5), (3,4), (4,3), (5,2), (6,1)
        8: 5,   # (2,6), (3,5), (4,4), (5,3), (6,2)
        9: 4,   # (3,6), (4,5), (5,4), (6,3)
        10: 3,  # (4,6), (5,5), (6,4)
        11: 2,  # (5,6), (6,5)
        12: 1   # (6,6)
    }
    
    # calculate probabilities
    probabilities = {}
    for dice_sum, num_ways in ways.items():
        probabilities[dice_sum] = (num_ways / 36) * 100
    
    return probabilities


def create_comparison_table(monte_carlo_probs, analytical_probs):
    """
    Creates comparison table of Monte Carlo vs analytical probabilities

    Parameters:
        monte_carlo_probs(dict): Monte Carlo probabilities
        analytical_probs(dict): Analytical probabilities

    Returns:
        list: List of tuples with comparison data.
    """
    comparison = []
    for dice_sum in range(2, 13):
        mc_prob = monte_carlo_probs[dice_sum]
        an_prob = analytical_probs[dice_sum]
        diff = abs(mc_prob - an_prob)
        comparison.append((dice_sum, mc_prob, an_prob, diff))
    
    return comparison


def plot_probabilities(monte_carlo_probs, analytical_probs, save_path="dice_probabilities.png"):
    """
    Creates bar chart comparing Monte Carlo and analytical probabilities

    Parameters:
        monte_carlo_probs(dict): Monte Carlo probabilities
        analytical_probs(dict): Analytical probabilities
        save_path(str): Path to save image
    """
    sums = list(range(2, 13))
    mc_values = [monte_carlo_probs[s] for s in sums]
    an_values = [analytical_probs[s] for s in sums]
    
    # create figure
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # bar positions
    x = range(len(sums))
    width = 0.35
    
    # create bars
    bars1 = ax.bar([i - width/2 for i in x], mc_values, width, 
                   label='Монте-Карло', color='steelblue', alpha=0.8)
    bars2 = ax.bar([i + width/2 for i in x], an_values, width, 
                   label='Аналітичні', color='coral', alpha=0.8)
    
    # configure plot
    ax.set_xlabel('Сума на кубиках', fontsize=12)
    ax.set_ylabel('Ймовірність (%)', fontsize=12)
    ax.set_title('Порівняння ймовірностей: Монте-Карло vs Аналітичні розрахунки', fontsize=14)
    ax.set_xticks(x)
    ax.set_xticklabels(sums)
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    
    # add value labels on bars
    for bar in bars1:
        height = bar.get_height()
        ax.annotate(f'{height:.1f}%',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=8)
    
    # save figure
    plt.tight_layout()
    plt.show()


def print_results(comparison, num_rolls):
    """
    Prints comparison results in formatted table

    Parameters:
        comparison(list): Comparison data
        num_rolls(int): Number of simulated rolls
    """
    print("=" * 70)
    print("МЕТОД МОНТЕ-КАРЛО: КИДАННЯ ДВОХ КУБИКІВ")
    print("=" * 70)
    print(f"\nКількість симуляцій: {num_rolls:,}")
    
    print("\n" + "-" * 70)
    print(f"{'Сума':^8}|{'Монте-Карло':^18}|{'Аналітична':^18}|{'Різниця':^12}")
    print("-" * 70)
    
    for dice_sum, mc_prob, an_prob, diff in comparison:
        mc_str = f"{mc_prob:.2f}% ({mc_prob/100*36:.2f}/36)"
        an_str = f"{an_prob:.2f}% ({int(an_prob/100*36)}/36)"
        print(f"{dice_sum:^8}|{mc_str:^18}|{an_str:^18}|{diff:^12.4f}%")
    
    print("-" * 70)
    
    # calculate average difference
    avg_diff = sum(row[3] for row in comparison) / len(comparison)
    print(f"\nСередня абсолютна різниця: {avg_diff:.4f}%")


if __name__ == "__main__":
    # set number of rolls
    NUM_ROLLS = 1000000
    
    # run Monte Carlo simulation
    monte_carlo_probs = monte_carlo_dice(NUM_ROLLS)
    
    # get analytical probabilities
    analytical_probs = get_analytical_probabilities()
    
    # create comparison table
    comparison = create_comparison_table(monte_carlo_probs, analytical_probs)
    
    # print results
    print_results(comparison, NUM_ROLLS)
    
    # create plot
    plot_probabilities(monte_carlo_probs, analytical_probs)
