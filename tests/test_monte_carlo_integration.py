"""Tests for Monte Carlo integration module."""

import pytest
import numpy as np
from src.utils.monte_carlo_integration import (
    f,
    monte_carlo_integration,
    analytical_integration,
    compare_methods
)


def test_function_f():
    """Test that function f(x) = x^2 works correctly."""
    assert f(0) == 0
    assert f(1) == 1
    assert f(2) == 4
    assert f(3) == 9
    assert f(-2) == 4


def test_function_f_with_array():
    """Test that function f works with numpy arrays."""
    x = np.array([0, 1, 2, 3])
    result = f(x)
    expected = np.array([0, 1, 4, 9])
    np.testing.assert_array_equal(result, expected)


def test_monte_carlo_integration_returns_float():
    """Test that monte_carlo_integration returns a float."""
    result = monte_carlo_integration(f, 0, 2, n=1000)
    assert isinstance(result, (float, np.floating))


def test_monte_carlo_integration_positive_result():
    """Test that integration result is positive for positive function."""
    result = monte_carlo_integration(f, 0, 2, n=10000)
    assert result > 0


def test_monte_carlo_integration_approximate_accuracy():
    """Test that Monte Carlo result is reasonably close to analytical value."""
    result = monte_carlo_integration(f, 0, 2, n=100000)
    expected = 8 / 3
    assert abs(result - expected) < 0.1


def test_monte_carlo_integration_with_different_bounds():
    """Test Monte Carlo integration with different bounds."""
    result = monte_carlo_integration(f, 1, 3, n=50000)
    expected, _ = analytical_integration(f, 1, 3)
    assert abs(result - expected) < 0.2


def test_analytical_integration_returns_tuple():
    """Test that analytical_integration returns a tuple."""
    result = analytical_integration(f, 0, 2)
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_analytical_integration_correct_value():
    """Test that analytical integration gives correct value for x^2."""
    result, error = analytical_integration(f, 0, 2)
    expected = 8 / 3
    assert abs(result - expected) < 1e-10


def test_analytical_integration_small_error():
    """Test that analytical integration has very small error."""
    result, error = analytical_integration(f, 0, 2)
    assert error < 1e-10


def test_compare_methods_returns_dict():
    """Test that compare_methods returns a dictionary."""
    result = compare_methods(f, 0, 2, n=10000)
    assert isinstance(result, dict)


def test_compare_methods_has_required_keys():
    """Test that compare_methods result has all required keys."""
    result = compare_methods(f, 0, 2, n=10000)
    required_keys = {
        'monte_carlo',
        'analytical',
        'error',
        'difference',
        'relative_error'
    }
    assert set(result.keys()) == required_keys


def test_compare_methods_analytical_correct():
    """Test that analytical result in compare_methods is correct."""
    result = compare_methods(f, 0, 2, n=10000)
    expected = 8 / 3
    assert abs(result['analytical'] - expected) < 1e-10


def test_compare_methods_reasonable_difference():
    """Test that difference between methods is reasonable."""
    result = compare_methods(f, 0, 2, n=100000)
    assert result['difference'] < 0.1


def test_compare_methods_relative_error_calculation():
    """Test that relative error is calculated correctly."""
    result = compare_methods(f, 0, 2, n=50000)
    expected_relative = (result['difference'] / result['analytical']) * 100
    assert abs(result['relative_error'] - expected_relative) < 1e-10


def test_monte_carlo_with_larger_samples():
    """Test that larger sample size improves accuracy."""
    result_small = monte_carlo_integration(f, 0, 2, n=1000)
    result_large = monte_carlo_integration(f, 0, 2, n=1000000)
    expected = 8 / 3

    error_small = abs(result_small - expected)
    error_large = abs(result_large - expected)

    assert error_large < error_small or error_large < 0.01


def test_compare_methods_positive_values():
    """Test that all values in compare_methods are positive for this case."""
    result = compare_methods(f, 0, 2, n=10000)
    assert result['monte_carlo'] > 0
    assert result['analytical'] > 0
    assert result['error'] >= 0
    assert result['difference'] >= 0
    assert result['relative_error'] >= 0
