"""
Simple Stock Buy-Sell Analyzer
Data Structures and Algorithms Project

Problem: Given stock prices, find the best day to buy and sell for maximum profit
Algorithms: Brute Force (O(n²)) vs Greedy (O(n))
"""

import time


# ==================== BRUTE FORCE APPROACH ====================
def brute_force_approach(prices):
    """
    Brute Force Algorithm - Check all possible buy-sell pairs
    
    How it works:
    1. Use two nested loops
    2. Outer loop picks buy day (i)
    3. Inner loop picks sell day (j) where j > i
    4. Calculate profit for each pair: prices[j] - prices[i]
    5. Keep track of maximum profit
    
    Time Complexity: O(n²) - Two nested loops
    Space Complexity: O(1) - Only uses a few variables
    
    Why O(n²)?
    - Outer loop runs n times
    - Inner loop runs n times for each outer iteration
    - Total operations: n × n = n²
    """
    n = len(prices)
    max_profit = 0
    buy_day = 0
    sell_day = 0
    
    # Check all possible pairs
    for i in range(n):  # Buy day
        for j in range(i + 1, n):  # Sell day (must be after buy day)
            profit = prices[j] - prices[i]
            
            # Update if we found a better profit
            if profit > max_profit:
                max_profit = profit
                buy_day = i
                sell_day = j
    
    return max_profit, buy_day, sell_day


# ==================== GREEDY APPROACH ====================
def greedy_approach(prices):
    """
    Greedy Algorithm - Find maximum profit in single pass
    
    How it works:
    1. Keep track of minimum price seen so far
    2. For each day, calculate profit if we sell today
    3. Update maximum profit if current profit is better
    4. Update minimum price if current price is lower
    
    Time Complexity: O(n) - Single loop through array
    Space Complexity: O(1) - Only uses a few variables
    
    Why O(n)?
    - Only one loop that runs n times
    - Constant work inside the loop
    - Total operations: n
    
    Why Greedy Works:
    - For any sell day, the best buy day is the minimum price before it
    - We track this minimum as we go, so we always have the best buy price
    - This guarantees we find the maximum profit
    """
    n = len(prices)
    
    if n < 2:
        return 0, 0, 0
    
    min_price = prices[0]  # Track minimum price so far
    max_profit = 0
    buy_day = 0
    sell_day = 0
    temp_buy_day = 0  # Temporary buy day (when we see new minimum)
    
    # Single pass through prices
    for i in range(1, n):
        # If current price is lower than minimum, update minimum
        if prices[i] < min_price:
            min_price = prices[i]
            temp_buy_day = i
        
        # Calculate profit if we sell today
        profit = prices[i] - min_price
        
        # Update maximum profit if current profit is better
        if profit > max_profit:
            max_profit = profit
            buy_day = temp_buy_day
            sell_day = i
    
    return max_profit, buy_day, sell_day


# ==================== DISPLAY FUNCTIONS ====================
def print_prices(prices):
    """Display stock prices in a formatted way"""
    print("\nStock Prices:")
    print("-" * 50)
    for day, price in enumerate(prices):
        print(f"Day {day}: ${price:.2f}")
    print("-" * 50)


def print_result(algorithm_name, max_profit, buy_day, sell_day, prices, execution_time):
    """Display results for an algorithm"""
    print(f"\n{'='*50}")
    print(f"{algorithm_name} RESULTS")
    print(f"{'='*50}")
    
    if max_profit > 0:
        print(f"Maximum Profit: ${max_profit:.2f}")
        print(f"Buy on Day {buy_day} at ${prices[buy_day]:.2f}")
        print(f"Sell on Day {sell_day} at ${prices[sell_day]:.2f}")
    else:
        print("No profit possible (prices only decrease)")
    
    print(f"Execution Time: {execution_time*1000:.6f} milliseconds")


def print_comparison():
    """Explain the comparison between algorithms"""
    print(f"\n{'='*50}")
    print("ALGORITHM COMPARISON")
    print(f"{'='*50}")
    
    print("\nBrute Force Approach:")
    print("  - Time Complexity: O(n²)")
    print("  - Checks ALL possible buy-sell pairs")
    print("  - Uses two nested loops")
    print("  - Slow for large datasets")
    print("  - Example: 1000 days = 1,000,000 operations")
    
    print("\nGreedy Approach:")
    print("  - Time Complexity: O(n)")
    print("  - Single pass through the array")
    print("  - Tracks minimum price as it goes")
    print("  - Fast even for large datasets")
    print("  - Example: 1000 days = 1,000 operations")
    
    print("\n✓ GREEDY IS MORE EFFICIENT!")
    print("  Reason: O(n) is much faster than O(n²)")
    print("  For 1000 days: Greedy is 1000x faster!")
    print("  Both give the SAME correct answer")


def highlight_buy_sell(prices, buy_day, sell_day):
    """Display prices with buy/sell days highlighted"""
    print("\nStock Prices with Buy/Sell Days:")
    print("-" * 50)
    for day, price in enumerate(prices):
        marker = ""
        if day == buy_day:
            marker = " ← BUY HERE"
        elif day == sell_day:
            marker = " ← SELL HERE"
        print(f"Day {day}: ${price:.2f}{marker}")
    print("-" * 50)


# ==================== MAIN PROGRAM ====================
def main():
    """Main function to run the stock analyzer"""
    print("="*50)
    print("STOCK BUY-SELL ANALYZER")
    print("Data Structures & Algorithms Project")
    print("="*50)
    
    # Get input from user
    print("\nEnter stock prices for each day:")
    n = int(input("How many days? "))
    
    prices = []
    for i in range(n):
        price = float(input(f"Day {i} price: $"))
        prices.append(price)
    
    # Display the prices
    print_prices(prices)
    
    # Run Brute Force Algorithm
    print("\n" + "="*50)
    print("RUNNING BRUTE FORCE ALGORITHM...")
    print("="*50)
    start_time = time.perf_counter()
    bf_profit, bf_buy, bf_sell = brute_force_approach(prices)
    bf_time = time.perf_counter() - start_time
    print_result("BRUTE FORCE", bf_profit, bf_buy, bf_sell, prices, bf_time)
    
    # Run Greedy Algorithm
    print("\n" + "="*50)
    print("RUNNING GREEDY ALGORITHM...")
    print("="*50)
    start_time = time.perf_counter()
    greedy_profit, greedy_buy, greedy_sell = greedy_approach(prices)
    greedy_time = time.perf_counter() - start_time
    print_result("GREEDY", greedy_profit, greedy_buy, greedy_sell, prices, greedy_time)
    
    # Show highlighted output
    if greedy_profit > 0:
        highlight_buy_sell(prices, greedy_buy, greedy_sell)
    
    # Print comparison
    print_comparison()
    
    # Show speedup
    if bf_time > 0:
        speedup = bf_time / greedy_time
        print(f"\n⚡ Greedy was {speedup:.2f}x FASTER than Brute Force!")
    
    print("\n" + "="*50)
    print("ANALYSIS COMPLETE")
    print("="*50)


# ==================== RUN THE PROGRAM ====================
if __name__ == "__main__":
    main()
