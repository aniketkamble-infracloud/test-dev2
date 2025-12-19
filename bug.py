def factorial(n):
  # Bug: The base case is missing or incorrect,
  # and it calls itself with the same input n.
  if n == 0:
    return 1
  else:
    return n * factorial(n) # Infinite recursion when n > 0
