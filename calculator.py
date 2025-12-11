def calculate_simple_interest(principal: float, rate: float, time: float) -> float:
  result = principal * rate * time / 100
  if not all(arg >= 0 for arg in [principal, rate, time]):
        raise ValueError("Аргументы principal, rate, time должны быть неотрицательными")
  return float(result)

def calculate_compound_interest(principal: float, rate: float, time: float, n: int = 1) -> float:
  result = principal * (1 + rate / (100 * n)) ** (n * time)
  if not all(arg >= 0 for arg in [principal, rate, time]):
    raise ValueError("Аргументы principal, rate, time должны быть неотрицательными")
  if not isinstance(n, int) or n <= 0:
    raise ValueError()
    
  return float(result)

def calculate_tax(amount: float, tax_rate: float) -> float:
  result = amount * tax_rate / 100
  if amount < 0:
    raise ValueError("Сумма должна быть неотрицательной")
  if not (0 < tax_rate < 100):
    raise ValueError()
  return float(result)