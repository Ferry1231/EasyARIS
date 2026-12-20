# Proof of CLM-001: Exact Degree-$r$ Bernstein Saturation Gap for $f(x) = x^2$ on $[-1, 1]$

**Assumption (`ASM-001`):** Let $x \in [-1, 1]$ with affine reparameterization $t = \frac{x + 1}{2} \in [0, 1]$, so $x = 2t - 1$ and $p(t) := f(2t - 1) = (2t - 1)^2 = 4t^2 - 4t + 1$. Let $r \ge 2$ be an integer, and let $b_{k,r}(t) = \binom{r}{k} t^k (1 - t)^{r - k}$ for $k = 0, \dots, r$ denote the degree-$r$ Bernstein basis on $[0, 1]$.

**Theorem (`CLM-001`):** For every integer $r \ge 2$, the unique degree-$r$ Bernstein representation $p(t) = \sum_{k=0}^{r} c_{k,r} b_{k,r}(t)$ has exact coefficients
$$c_{k,r} = \frac{(2k - r)^2 - r}{r(r - 1)}, \qquad k = 0, 1, \dots, r.$$
Consequently, the degree-$r$ Bernstein lower bound $\gamma_{\mathrm{Bern}}(r) := \min_{0 \le k \le r} c_{k,r}$ satisfies the exact parity-resolved saturation identity (since $f^* = \min_{x \in [-1,1]} x^2 = 0$):
$$\gamma_{\mathrm{Bern}}(r) - f^* = \begin{cases} -\dfrac{1}{r - 1}, & \text{if } r \ge 2 \text{ is even}, \\[6pt] -\dfrac{1}{r}, & \text{if } r \ge 3 \text{ is odd}. \end{cases}$$

## Step-by-Step Proof

1. **Exact Monomial Identities in the Degree-$r$ Bernstein Basis ($r \ge 2$):**
   By the binomial theorem, $\sum_{k=0}^{r} b_{k,r}(t) = (t + (1 - t))^r = 1$.
   For $t$, using $k \binom{r}{k} = r \binom{r - 1}{k - 1}$ for $k \ge 1$:
   $$\sum_{k=0}^{r} \frac{k}{r} b_{k,r}(t) = t \sum_{j=0}^{r-1} \binom{r - 1}{j} t^j (1 - t)^{r - 1 - j} = t.$$
   For $t^2$ (valid for every $r \ge 2$), using $k(k - 1)\binom{r}{k} = r(r - 1)\binom{r - 2}{k - 2}$ for $k \ge 2$:
   $$\sum_{k=0}^{r} \frac{k(k - 1)}{r(r - 1)} b_{k,r}(t) = t^2 \sum_{j=0}^{r-2} \binom{r - 2}{j} t^j (1 - t)^{r - 2 - j} = t^2.$$

2. **Exact Bernstein Coefficients of $p(t) = 4t^2 - 4t + 1$:**
   By linearity and uniqueness of the Bernstein basis $\{b_{k,r}\}_{k=0}^{r}$ of $\mathbb{R}_{\le r}[t]$:
   $$c_{k,r} = 4\frac{k(k - 1)}{r(r - 1)} - 4\frac{k}{r} + 1 = \frac{4k(k - 1) - 4k(r - 1) + r(r - 1)}{r(r - 1)} = \frac{4k^2 - 4kr + r^2 - r}{r(r - 1)} = \frac{(2k - r)^2 - r}{r(r - 1)}.$$

3. **Exact Minimization Over $k \in \{0, 1, \dots, r\}$:**
   Because $r(r - 1) > 0$ for all $r \ge 2$, minimizing $c_{k,r}$ over $k \in \{0, \dots, r\}$ is equivalent to minimizing $(2k - r)^2$:
   - **Case 1 ($r = 2m$ even, $m \ge 1$):** Setting $k = m = r/2 \in \{0, \dots, r\}$ achieves $2k - r = 0$, the global minimum of $(2k - r)^2 \ge 0$. Thus
     $$\gamma_{\mathrm{Bern}}(r) = c_{r/2, r} = \frac{0 - r}{r(r - 1)} = -\frac{1}{r - 1}.$$
   - **Case 2 ($r = 2m + 1$ odd, $m \ge 1$):** For every integer $k$, $2k - r$ is an odd integer, so $|2k - r| \ge 1$ with equality attained at $k = m$ and $k = m + 1$ (both inside $\{0, \dots, r\}$). Thus
     $$\gamma_{\mathrm{Bern}}(r) = c_{m, r} = c_{m+1, r} = \frac{1 - r}{r(r - 1)} = -\frac{1}{r}.$$

4. **Boundary Check:** At $r = 2$, $c_{0,2} = 1, c_{1,2} = -1, c_{2,2} = 1$, matching $1(1-t)^2 - 2t(1-t) + t^2 = (2t - 1)^2$ with minimum $-1 = -1/(2-1)$. At $r = 3$, $c_{0,3} = 1, c_{1,3} = -1/3, c_{2,3} = -1/3, c_{3,3} = 1$, with minimum $-1/3 = -1/3$. QED.
