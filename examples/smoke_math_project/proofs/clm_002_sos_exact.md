# Proof of CLM-002: Exact Degree-2 Sum-of-Squares (SOS) Zero-Gap Certificate for $f(x) = x^2$

**Assumption (`ASM-001`):** $f(x) = x^2$ on $[-1, 1]$ with true global minimum $f^* = 0$.

**Theorem (`CLM-002`):** At relaxation degree $r = 2$, the Putinar / sum-of-squares relaxation
$$\gamma_{\mathrm{SOS}}(2) := \sup\bigl\{\gamma \in \mathbb{R} : f(x) - \gamma = m(x)^\top Q\, m(x) + s_0 (1 - x^2),\; Q \succeq 0,\; s_0 \ge 0\bigr\}, \qquad m(x) = \begin{pmatrix} 1 \\ x \end{pmatrix},$$
attains $\gamma_{\mathrm{SOS}}(2) = f^* = 0$ (exact gap $0$).

## Step-by-Step Proof

1. **Lower-Bound Feasibility ($\gamma_{\mathrm{SOS}}(2) \ge 0$):**
   Choose $\gamma = 0$, $s_0 = 0 \ge 0$, and the $2 \times 2$ symmetric matrix
   $$Q = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}.$$
   - **Positive Semidefiniteness:** For every $v = (v_0, v_1)^\top \in \mathbb{R}^2$, $v^\top Q v = v_1^2 \ge 0$ (equivalently, all principal minors of $Q$ are $0, 1, \det(Q)=0 \ge 0$ and eigenvalues are $0, 1 \ge 0$). Hence $Q \succeq 0$.
   - **Exact Polynomial Identity:**
     $$m(x)^\top Q\, m(x) + 0\cdot (1 - x^2) = \begin{pmatrix} 1 & x \end{pmatrix} \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 \\ x \end{pmatrix} = x^2 = f(x) - 0.$$
   Therefore $\gamma = 0$ is SOS-feasible, proving $\gamma_{\mathrm{SOS}}(2) \ge 0$.

2. **Upper Bound ($\gamma_{\mathrm{SOS}}(2) \le 0$):**
   For any feasible $(\gamma, Q, s_0)$ with $Q \succeq 0$ and $s_0 \ge 0$, evaluating at $x = 0 \in [-1, 1]$ gives
   $$0 - \gamma = f(0) - \gamma = m(0)^\top Q\, m(0) + s_0(1 - 0^2) \ge 0 \implies \gamma \le 0.$$

3. **Conclusion:** Combining both inequalities yields $\gamma_{\mathrm{SOS}}(2) = 0 = f^*$, so the relaxation gap is identically $\gamma_{\mathrm{SOS}}(2) - f^* = 0$ at degree $r = 2$ (whereas the linear Bernstein relaxation retains gap $-1/(r - 1)$ for even $r$ and $-1/r$ for odd $r$). QED.
