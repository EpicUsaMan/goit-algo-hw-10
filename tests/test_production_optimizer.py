"""Tests for production optimization module."""

import pytest
from src.utils.production_optimizer import optimize_production


def test_optimize_production_returns_dict():
    """Test that optimize_production returns a dictionary."""
    result = optimize_production()
    assert isinstance(result, dict)


def test_optimize_production_has_required_keys():
    """Test that result contains all required keys."""
    result = optimize_production()
    required_keys = {'status', 'lemonade', 'fruit_juice', 'total_products'}
    assert set(result.keys()) == required_keys


def test_optimize_production_status_optimal():
    """Test that the solution status is Optimal."""
    result = optimize_production()
    assert result['status'] == 'Optimal'


def test_optimize_production_non_negative():
    """Test that production quantities are non-negative."""
    result = optimize_production()
    assert result['lemonade'] >= 0
    assert result['fruit_juice'] >= 0
    assert result['total_products'] >= 0


def test_optimize_production_respects_water_constraint():
    """Test that water constraint is respected."""
    result = optimize_production()
    water_used = 2 * result['lemonade'] + 1 * result['fruit_juice']
    assert water_used <= 100


def test_optimize_production_respects_sugar_constraint():
    """Test that sugar constraint is respected."""
    result = optimize_production()
    sugar_used = result['lemonade']
    assert sugar_used <= 50


def test_optimize_production_respects_lemon_constraint():
    """Test that lemon juice constraint is respected."""
    result = optimize_production()
    lemon_used = result['lemonade']
    assert lemon_used <= 30


def test_optimize_production_respects_puree_constraint():
    """Test that fruit puree constraint is respected."""
    result = optimize_production()
    puree_used = 2 * result['fruit_juice']
    assert puree_used <= 40


def test_optimize_production_total_matches_sum():
    """Test that total_products equals sum of individual products."""
    result = optimize_production()
    assert result['total_products'] == result['lemonade'] + result['fruit_juice']


def test_optimize_production_values_are_integers():
    """Test that all production quantities are integers."""
    result = optimize_production()
    assert isinstance(result['lemonade'], int)
    assert isinstance(result['fruit_juice'], int)
    assert isinstance(result['total_products'], int)


def test_optimize_production_maximizes_output():
    """Test that the solution produces expected maximum output."""
    result = optimize_production()
    assert result['total_products'] == 50
    assert result['lemonade'] == 30
    assert result['fruit_juice'] == 20
