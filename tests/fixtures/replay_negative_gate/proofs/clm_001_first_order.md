# Proof of CLM-001 (First-Order Bernstein Bound)

For $f \in C^2([-1,1])$ with $|f''(x)| \le M$, Taylor's theorem gives
$|f(y) - f(x) - f'(x)(y-x)| \le \frac{M}{2}(y-x)^2$.
Applying the positive linear Bernstein operator $B_r$ on $[-1,1]$ (mapped linearly from $[0,1]$) preserves affine functions ($B_r(1)=1$, $B_r(y)=x$) and yields variance $B_r((y-x)^2)(x) = \frac{1-x^2}{r} \le \frac{1}{r}$.
Therefore $|B_r(f)(x) - f(x)| \le \frac{M}{2r}$ uniformly on $[-1,1]$. QED.
