# Homework Assignment 10 - Optimization and Integration

![Coverage](coverage.svg)

This repository contains solutions for homework assignment 10, focusing on production optimization using linear programming and numerical integration using the Monte Carlo method.

## Requirements

- Python 3.8+
- Dependencies listed in `requirements.txt`

## Installation

1. Clone the repository
2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```
3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Task 1: Production Optimization

Optimize production of "Lemonade" and "Fruit Juice" using linear programming with PuLP library.

### Resources:
- Water: 100 units
- Sugar: 50 units
- Lemon Juice: 30 units
- Fruit Puree: 40 units

### Production Requirements:
- **Lemonade** (per unit): 2 Water, 1 Sugar, 1 Lemon Juice
- **Fruit Juice** (per unit): 2 Fruit Puree, 1 Water

### Usage Example:

```python
from src.utils.production_optimizer import optimize_production

result = optimize_production()
print(f"Production Status: {result['status']}")
print(f"Lemonade to produce: {result['lemonade']} units")
print(f"Fruit Juice to produce: {result['fruit_juice']} units")
print(f"Total products: {result['total_products']} units")
```

### Expected Output:

```
Production Status: Optimal
Lemonade to produce: 30 units
Fruit Juice to produce: 20 units
Total products: 50 units
```

### Methods:

- `optimize_production()`: Solves the linear programming problem and returns optimal production quantities

## Task 2: Monte Carlo Integration

Calculate the definite integral of function f(x) = x² from 0 to 2 using Monte Carlo method and compare with analytical solution.

### Usage Example:

```python
from src.utils.monte_carlo_integration import (
    f,
    monte_carlo_integration,
    analytical_integration,
    compare_methods
)

# Calculate integral using Monte Carlo method
mc_result = monte_carlo_integration(f, 0, 2, n=100000)
print(f"Monte Carlo result: {mc_result:.6f}")

# Calculate using analytical method (scipy.integrate.quad)
analytical_result, error = analytical_integration(f, 0, 2)
print(f"Analytical result: {analytical_result:.6f} ± {error:.2e}")

# Compare both methods
comparison = compare_methods(f, 0, 2, n=100000)
print(f"\nComparison:")
print(f"Monte Carlo: {comparison['monte_carlo']:.6f}")
print(f"Analytical: {comparison['analytical']:.6f}")
print(f"Difference: {comparison['difference']:.6f}")
print(f"Relative Error: {comparison['relative_error']:.2f}%")
```

### Expected Output:

```
Monte Carlo result: 2.667123
Analytical result: 2.666667 ± 2.96e-14

Comparison:
Monte Carlo: 2.667123
Analytical: 2.666667
Difference: 0.000456
Relative Error: 0.02%
```

### Methods:

- `f(x)`: Function to integrate (x²)
- `monte_carlo_integration(func, a, b, n)`: Calculate integral using Monte Carlo method with n samples
- `analytical_integration(func, a, b)`: Calculate integral using scipy.integrate.quad
- `compare_methods(func, a, b, n)`: Compare both methods and return detailed statistics

## Conclusions

### Monte Carlo Integration Analysis

The Monte Carlo method was tested for calculating ∫₀² x² dx (analytical result = 8/3 ≈ 2.6667) using 100 independent runs at each sample size with 10 warmup runs for accurate timing.

#### Empirical Results

| Sample Size | Avg Rel Error | Std Dev | Avg Time (ms) | Std Time (ms) | Time Overhead | Error Reduction | Efficiency |
|-------------|---------------|---------|---------------|---------------|---------------|-----------------|------------|
| 1,000       | 2.23%         | 0.0763  | 0.0108        | 0.0011        | 1.0×          | 1.0×            | 1.00       |
| 10,000      | 0.75%         | 0.0246  | 0.0635        | 0.0144        | 5.9×          | 3.0×            | 0.51       |
| 100,000     | 0.23%         | 0.0075  | 1.5934        | 0.0827        | 147×          | 9.7×            | 0.07       |
| 1,000,000   | 0.08%         | 0.0026  | 10.4229       | 0.3543        | 962×          | 29.2×           | 0.03       |

**Key Findings:**

1. **Convergence Validation**: Standard deviation decreases by ~3× when samples increase 10×, confirming the theoretical 1/√n convergence rate (expected √10 ≈ 3.16×).

2. **Speed vs Accuracy Tradeoff**: Diminishing returns are evident—each 10× increase in sample size costs ~6-10× more execution time but only improves accuracy by ~3×. Efficiency (error reduction per unit time) drops from 1.00 to 0.03 as sample size increases from 1,000 to 1,000,000.

3. **Optimal Balance**: n=100,000 provides the best practical tradeoff with 0.23% error in 1.6 ms—accurate enough for most applications while maintaining reasonable execution time.

4. **Timing Stability**: Execution time scales linearly with sample size. Timing variability (coefficient of variation) ranges from 3-23%, with larger sample sizes showing more stable measurements.

**Practical Recommendations:**
- **Real-time applications** (< 0.1 ms needed): n=10,000 (0.75% error)
- **Standard applications** (< 0.5% error needed): n=100,000 (1.6 ms)
- **High precision** (< 0.1% error needed): n=1,000,000 (10.4 ms)

**Overall Assessment**: The implementation correctly follows Monte Carlo convergence principles. For this one-dimensional integral, analytical methods (scipy.integrate.quad with error < 1e-10) are more efficient. However, Monte Carlo's value lies in multi-dimensional problems where traditional methods become exponentially expensive—this analysis provides empirical validation of its convergence properties and computational tradeoffs.
