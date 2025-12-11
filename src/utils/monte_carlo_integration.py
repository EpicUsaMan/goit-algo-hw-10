"""Monte Carlo integration module."""

import numpy as np
from scipy.integrate import quad


def f(x):
    """
    Function to integrate: f(x) = x^2.

    Args:
        x: Input value or array

    Returns:
        float or np.ndarray: Result of x^2
    """
    return x ** 2


def monte_carlo_integration(func, a, b, n=100000):
    """
    Calculate definite integral using Monte Carlo method.

    This method approximates the integral by randomly sampling points
    in the rectangle defined by [a, b] x [0, max_value] and calculating
    the ratio of points that fall under the curve.

    Args:
        func: Function to integrate
        a: Lower bound of integration
        b: Upper bound of integration
        n: Number of random samples (default: 100000)

    Returns:
        float: Approximate value of the integral
    """
    x_random = np.random.uniform(a, b, n)
    y_random = func(x_random)

    average_value = np.mean(y_random)
    integral = average_value * (b - a)

    return integral


def analytical_integration(func, a, b):
    """
    Calculate definite integral using scipy.integrate.quad.

    Args:
        func: Function to integrate
        a: Lower bound of integration
        b: Upper bound of integration

    Returns:
        tuple: (integral_value, error_estimate)
    """
    result, error = quad(func, a, b)
    return result, error


def compare_methods(func, a, b, n=100000):
    """
    Compare Monte Carlo integration with analytical method.

    Args:
        func: Function to integrate
        a: Lower bound of integration
        b: Upper bound of integration
        n: Number of random samples for Monte Carlo method

    Returns:
        dict: Dictionary containing:
            - 'monte_carlo': Result from Monte Carlo method
            - 'analytical': Result from quad method
            - 'error': Estimated error from quad
            - 'difference': Absolute difference between methods
            - 'relative_error': Relative error as percentage
    """
    mc_result = monte_carlo_integration(func, a, b, n)
    analytical_result, error = analytical_integration(func, a, b)

    difference = abs(mc_result - analytical_result)
    relative_error = (difference / analytical_result) * 100

    return {
        'monte_carlo': mc_result,
        'analytical': analytical_result,
        'error': error,
        'difference': difference,
        'relative_error': relative_error
    }
