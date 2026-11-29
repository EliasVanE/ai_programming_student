"""
Oefening 1: OSQP Basis
=======================
"""
import numpy as np
import osqp
from scipy.sparse import csc_matrix


def solve_qp(P, q, A, l, u):
    prob = osqp.OSQP()
    prob.setup(csc_matrix(P), q, csc_matrix(A), l, u)
    result = prob.solve()
    return result.x


Infinity = np.inf
Min_Infinity = -np.inf


def solve_linear(c, G, h):
    """Los een lineair probleem met bovenlimieten op.

    Minimaliseer c.T @ x met G @ x <= h en x >= 0.

    Parameters:
        c (array): lineaire kostvector.
        G (array): constraintmatrix voor de bovenlimieten.
        h (array): bovenlimieten van G @ x.

    Returns:
        np.ndarray: de optimale waarden van x.
    """
    # TODO: bouw P (nul-matrix), A (G + eenheidsmatrix) en de grenzen l, u.
    # Rijen van G: ondergrens -inf, bovengrens h.
    # Rijen van de eenheidsmatrix: ondergrens 0, bovengrens +inf.
    n = len(c)          
    m = len(G)         

    P = csc_matrix((n, n))

    q = np.array(c, dtype=float)

    A_rijen = []
    l_lijst = []
    u_lijst = []

    for i in range(m):
        A_rijen.append(G[i])
        l_lijst.append(-np.inf)
        u_lijst.append(h[i])

    for i in range(n):
        rij = [0.0] * n     
        rij[i] = 1.0        
        
        A_rijen.append(rij)
        l_lijst.append(0.0)
        u_lijst.append(np.inf)

    A = csc_matrix(np.array(A_rijen))
    l = np.array(l_lijst)
    u = np.array(u_lijst)

    prob = osqp.OSQP()
    prob.setup(P, q, A, l, u)

    result = prob.solve()
    return result.x


class FabriekOptimizer:
    """Optimaliseer het productieproces van twee producten."""

    def __init__(self, x_limit=100.0, y_limit=90.0, profit_a=5.0, profit_b=8.0):
        self.x_limit = x_limit
        self.y_limit = y_limit
        self.profit_a = profit_a
        self.profit_b = profit_b

    def optimize(self):
        """Bereken het aantal AquaSparkles en BioBursts met maximale winst.

        Returns:
            tuple: het aantal AquaSparkles en BioBursts.
        """
        # TODO: stel P, q, A, l, u op en los op met OSQP.
        # q = -profit (maximaliseren is tegengesteld minimaliseren).
        # AquaSparkle: 2 eenheden X, 1 eenheid Y, winst €5
        # BioBurst: 1 eenheid X, 3 eenheden Y, winst €8
        # P is een 2x2 nulmatrix (lineair probleem, geen kwadratische termen)
        P = csc_matrix((2, 2))

        # q = -profit (maximaliseren is het tegengestelde minimaliseren)
        q = np.array([-self.profit_a, -self.profit_b], dtype=float)

        # Beperkingenmatrix A voor:
        #2a + 1b <= x_limit
        #1a + 3b <= y_limit
        #a >= 0
        #b >= 0
        A = csc_matrix(
            [[2.0, 1.0], [1.0, 3.0], [1.0, 0.0], [0.0, 1.0]]
        )

        # lower en upper (l <= Ax <= u)
        l = np.array([Min_Infinity, Min_Infinity, 0.0, 0.0])
        u = np.array([self.x_limit, self.y_limit, Infinity, Infinity])

        
        prob = osqp.OSQP()
        prob.setup(P, q, A, l, u)
        res = prob.solve()

        a, b = res.x
        return round(float(a)), round(float(b))


if __name__ == "__main__":
    example_P = np.array([[4, 1], [1, 2]])
    example_q = np.array([1, 1])
    example_A = np.array([[1, 1], [-1, 2], [2, 1]])
    example_l = np.array([1, 0, 2])
    example_u = np.array([2, 2, 3])

    x = solve_qp(example_P, example_q, example_A, example_l, example_u)
    print("Oefening 1:", np.round(x, 3))

    factory = FabriekOptimizer()
    a, b = factory.optimize()
    print(f"Oefening 3: a = {a:.1f}, b = {b:.1f}")