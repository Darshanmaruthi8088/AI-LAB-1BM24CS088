
from sympy import symbols
from sympy.logic.boolalg import to_cnf

P, Q, R = symbols('P Q R')

expression = (P >> Q) & (Q >> R)

cnf = to_cnf(expression, simplify=True)

print("Original expression:", expression)
print("CNF expression:", cnf)