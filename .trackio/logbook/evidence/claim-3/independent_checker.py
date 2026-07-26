#!/usr/bin/env python3
"""Evaluator-visible exact checker for Claim 3."""

from fractions import Fraction
from math import comb

n = 20
theta = Fraction(1, 4)
p = theta  # q0=q1=1
probability = Fraction(0)
naive = Fraction(0)
adjusted = Fraction(0)
for k in range(n + 1):
    mass = comb(n, k) * p**k * (1 - p) ** (n - k)
    p_hat = Fraction(k, n)
    theta_hat = (p_hat + 1 - 1) / (1 + 1 - 1)
    probability += mass
    naive += mass * p_hat
    adjusted += mass * theta_hat

assert probability == 1
assert naive == adjusted == theta
assert not abs(adjusted - theta) < abs(naive - theta)
print("total_probability=1")
print("expected_naive=1/4")
print("expected_adjusted=1/4")
print("strict_inequality_holds=false")
print("CLAIM3_INDEPENDENT_CHECK=PASS")
