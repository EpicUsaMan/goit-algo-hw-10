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

After implementing and testing the Monte Carlo integration method for calculating the definite integral of f(x) = x² from 0 to 2, the following conclusions can be drawn:

1. **Accuracy**: The Monte Carlo method provides a good approximation of the integral value. With 100,000 samples, the typical relative error is less than 0.1%, which is acceptable for most practical applications.

2. **Analytical Verification**: The exact value of the integral ∫₀² x² dx = [x³/3]₀² = 8/3 ≈ 2.666667. This matches perfectly with the result from scipy.integrate.quad (error < 1e-10), confirming the correctness of our analytical benchmark.

3. **Convergence**: The accuracy of the Monte Carlo method improves with the number of samples:
   - n=1,000: typical error ~1-5%
   - n=10,000: typical error ~0.1-1%
   - n=100,000: typical error ~0.01-0.1%
   - n=1,000,000: typical error ~0.001-0.01%

4. **Randomness**: Due to the stochastic nature of the Monte Carlo method, results vary slightly between runs. This is expected behavior and the variance decreases proportionally to 1/√n.

5. **Efficiency**: While the Monte Carlo method requires many samples for high accuracy, it has significant advantages for:
   - Multi-dimensional integrals (where traditional methods become exponentially expensive)
   - Complex integration domains
   - Functions that are difficult to integrate analytically

6. **Practical Application**: For this simple one-dimensional integral, analytical methods (or numerical methods like Simpson's rule or Gaussian quadrature) are more efficient. However, the Monte Carlo method demonstrates its reliability and serves as a foundation for more complex integration problems.

**Overall verdict**: The Monte Carlo integration method successfully computes the definite integral with acceptable accuracy. The comparison with scipy.integrate.quad confirms the correctness of the implementation, validating the Monte Carlo approach as a viable numerical integration technique.
