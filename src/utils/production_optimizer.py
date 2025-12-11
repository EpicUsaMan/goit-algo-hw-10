"""Production optimization module using linear programming."""

from pulp import LpMaximize, LpProblem, LpVariable, LpStatus, value


def optimize_production():
    """
    Optimize production of Lemonade and Fruit Juice using linear programming.

    Resources:
    - Water: 100 units
    - Sugar: 50 units
    - Lemon Juice: 30 units
    - Fruit Puree: 40 units

    Lemonade recipe (per unit):
    - Water: 2 units
    - Sugar: 1 unit
    - Lemon Juice: 1 unit

    Fruit Juice recipe (per unit):
    - Fruit Puree: 2 units
    - Water: 1 unit

    Returns:
        dict: A dictionary containing:
            - 'status': Solution status
            - 'lemonade': Number of Lemonade units to produce
            - 'fruit_juice': Number of Fruit Juice units to produce
            - 'total_products': Total number of products produced
    """
    problem = LpProblem("Production_Optimization", LpMaximize)

    lemonade = LpVariable("Lemonade", lowBound=0, cat='Integer')
    fruit_juice = LpVariable("Fruit_Juice", lowBound=0, cat='Integer')

    problem += lemonade + fruit_juice, "Total_Products"

    problem += 2 * lemonade + 1 * fruit_juice <= 100, "Water_Constraint"
    problem += 1 * lemonade <= 50, "Sugar_Constraint"
    problem += 1 * lemonade <= 30, "Lemon_Juice_Constraint"
    problem += 2 * fruit_juice <= 40, "Fruit_Puree_Constraint"

    problem.solve()

    return {
        'status': LpStatus[problem.status],
        'lemonade': int(value(lemonade)),
        'fruit_juice': int(value(fruit_juice)),
        'total_products': int(value(problem.objective))
    }
