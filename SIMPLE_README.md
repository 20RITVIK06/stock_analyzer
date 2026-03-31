# Simple Stock Buy-Sell Analyzer

A straightforward implementation comparing Brute Force vs Greedy algorithms for the stock buy-sell problem.

## Problem Statement

Given an array of stock prices where each element represents the price on a particular day, find the best day to buy and the best day to sell to maximize profit.

## Algorithms Implemented

### 1. Brute Force Approach
- **Time Complexity**: O(n²)
- **How it works**: Checks all possible buy-sell pairs using two nested loops
- **Pros**: Simple to understand, guaranteed to find the answer
- **Cons**: Slow for large datasets

### 2. Greedy Approach
- **Time Complexity**: O(n)
- **How it works**: Single pass tracking minimum price and maximum profit
- **Pros**: Very fast, optimal solution
- **Cons**: Requires understanding of the greedy strategy

## How to Run

```bash
python simple_stock_analyzer.py
```

## Example Usage

```
How many days? 7
Day 0 price: $100
Day 1 price: $80
Day 2 price: $120
Day 3 price: $130
Day 4 price: $70
Day 5 price: $90
Day 6 price: $110
```

## Sample Output

```
BRUTE FORCE RESULTS
Maximum Profit: $50.00
Buy on Day 1 at $80.00
Sell on Day 3 at $130.00
Execution Time: 0.000234 milliseconds

GREEDY RESULTS
Maximum Profit: $50.00
Buy on Day 1 at $80.00
Sell on Day 3 at $130.00
Execution Time: 0.000089 milliseconds

⚡ Greedy was 2.63x FASTER than Brute Force!
```

## Key Concepts Demonstrated

1. **Brute Force Algorithm**: Exhaustive search checking all possibilities
2. **Greedy Algorithm**: Making optimal local choices for global optimum
3. **Time Complexity Analysis**: O(n²) vs O(n)
4. **Algorithm Comparison**: Performance measurement and analysis

## Why Greedy is Better

- **Speed**: O(n) is much faster than O(n²)
- **Scalability**: For 1000 days, Greedy is 1000x faster
- **Correctness**: Both algorithms give the same correct answer
- **Efficiency**: Uses less computational resources

## Code Structure

```
simple_stock_analyzer.py
├── brute_force_approach()    # O(n²) algorithm
├── greedy_approach()          # O(n) algorithm
├── print_prices()             # Display prices
├── print_result()             # Display results
├── print_comparison()         # Compare algorithms
├── highlight_buy_sell()       # Highlight buy/sell days
└── main()                     # Main program
```

## Learning Outcomes

- Understanding of algorithm complexity (Big O notation)
- Comparison of different algorithmic approaches
- Trade-offs between simplicity and efficiency
- Practical application of greedy algorithms
- Performance measurement and analysis

## Requirements

- Python 3.x
- No external libraries needed (uses only built-in modules)

## Test Cases

Try these inputs to test the program:

**Test 1: Simple Increasing**
```
Days: 5
Prices: 1, 2, 3, 4, 5
Expected: Buy Day 0, Sell Day 4, Profit: $4
```

**Test 2: Simple Decreasing**
```
Days: 5
Prices: 5, 4, 3, 2, 1
Expected: No profit possible
```

**Test 3: Valley and Peak**
```
Days: 6
Prices: 7, 1, 5, 3, 6, 4
Expected: Buy Day 1, Sell Day 4, Profit: $5
```

## Complexity Analysis

| Algorithm | Time | Space | Operations (n=1000) |
|-----------|------|-------|---------------------|
| Brute Force | O(n²) | O(1) | 1,000,000 |
| Greedy | O(n) | O(1) | 1,000 |

**Speedup**: Greedy is 1000x faster for 1000 days!

---

**Author**: DAA Project  
**Language**: Python 3  
**Concepts**: Brute Force, Greedy Algorithm, Time Complexity
