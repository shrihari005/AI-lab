def is_variable(x):
    return isinstance(x, str) and x[0].islower()

def unify(x, y, theta=None):
    if theta is None:
        theta = {}
    if x == y:
        return theta
    if is_variable(x):
        return unify_var(x, y, theta)
    if is_variable(y):
        return unify_var(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for a, b in zip(x, y):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None

def unify_var(var, x, theta):
    if var in theta:
        return unify(theta[var], x, theta)
    if x in theta:
        return unify(var, theta[x], theta)
    new_theta = theta.copy()
    new_theta[var] = x
    return new_theta

def subst(theta, expr):
    if isinstance(expr, tuple):
        return tuple(subst(theta, e) for e in expr)
    if is_variable(expr) and expr in theta:
        return subst(theta, theta[expr])
    return expr

counter = 0
def standardize_apart(clause):
    global counter
    counter += 1
    mapping = {}
    def replace(term):
        if isinstance(term, tuple):
            return tuple(replace(t) for t in term)
        if is_variable(term):
            if term not in mapping:
                mapping[term] = f"{term}_{counter}"
            return mapping[term]
        return term
    return frozenset((lit[0], lit[1], replace(lit[2])) for lit in clause)

def negate_literal(lit):
    neg, pred, args = lit
    return (not neg, pred, args)

def format_literal(lit):
    neg, pred, args = lit
    prefix = "~" if neg else ""
    return f"{prefix}{pred}({', '.join(args)})"

def format_clause(clause):
    if not clause:
        return "{}"
    return " V ".join(format_literal(lit) for lit in clause)

def resolve(ci, cj):
    resolvents = []
    for li in ci:
        for lj in cj:
            if li[0] != lj[0] and li[1] == lj[1] and len(li[2]) == len(lj[2]):
                theta = unify(li[2], lj[2])
                if theta is not None:
                    new_ci = {(l[0], l[1], subst(theta, l[2])) for l in ci if l != li}
                    new_cj = {(l[0], l[1], subst(theta, l[2])) for l in cj if l != lj}
                    resolvent = frozenset(new_ci | new_cj)
                    resolvents.append((resolvent, theta))
    return resolvents

def fol_resolution(kb, query):
    neg_query = frozenset([negate_literal(query)])
    clauses = list(kb) + [neg_query]
    seen = set(clauses)
    
    while True:
        new_clauses = []
        n = len(clauses)
        for i in range(n):
            for j in range(i + 1, n):
                ci = standardize_apart(clauses[i])
                cj = standardize_apart(clauses[j])
                for resolvent, theta in resolve(ci, cj):
                    if not resolvent:
                        print(f"Resolved: {format_clause(clauses[i])}  AND  {format_clause(clauses[j])}")
                        print(f"Substitution: {theta}")
                        print("Result: {} (Empty Clause)\n")
                        return True
                    if resolvent not in seen:
                        seen.add(resolvent)
                        new_clauses.append(resolvent)
                        print(f"Resolved: {format_clause(clauses[i])}  AND  {format_clause(clauses[j])}")
                        print(f"Substitution: {theta}")
                        print(f"New Clause: {format_clause(resolvent)}\n")
        if not new_clauses:
            return False
        clauses.extend(new_clauses)

kb = [
    frozenset([(True, "food", ("x",)), (False, "likes", ("John", "x"))]),
    frozenset([(False, "food", ("Apple",))]),
    frozenset([(False, "food", ("vegetables",))]),
    frozenset([(True, "eats", ("y", "z")), (False, "killed", ("y",)), (False, "food", ("z",))]),
    frozenset([(False, "eats", ("Anil", "Peanuts"))]),
    frozenset([(False, "alive", ("Anil",))]),
    frozenset([(True, "eats", ("Anil", "w")), (False, "eats", ("Harry", "w"))]),
    frozenset([(False, "killed", ("g",)), (False, "alive", ("g",))]),
    frozenset([(True, "alive", ("k",)), (True, "killed", ("k",))])
]

query = (False, "likes", ("John", "Peanuts"))

result = fol_resolution(kb, query)
print(f"Query: {format_literal(query)}")
print(f"Proven: {result}")

print()
print("SHRIHARI SUDHAKAR BADIGER: 1BM25CS522")
