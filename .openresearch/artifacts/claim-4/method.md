# Claim 4 method

Let the allocation-dependent part of squared Equation 6 width be
`A/x+B/(M-x)`, where `x=m0_tilde`,
`A=(1-theta_tilde)^2 q0_tilde(1-q0_tilde)`, and
`B=theta_tilde^2 q1_tilde(1-q1_tilde)`.

Differentiation gives the unique continuous optimum

`x/(M-x)=((1-theta_tilde)/theta_tilde)
sqrt(q0_tilde(1-q0_tilde)/(q1_tilde(1-q1_tilde)))`.

Write `q0_tilde=1-a epsilon`, `q1_tilde=1-b epsilon` for fixed positive
`a,b`. Equation 7's adjusted estimator has `theta_tilde -> p_tilde`, while
`sqrt(q0_tilde/q1_tilde)->1`. The exact ratio therefore converges to
`(1/p_tilde-1)sqrt((1-q0_tilde)/(1-q1_tilde))`, exactly the proposition.

The numerical checker predeclares `p_tilde={0.2,0.5,0.8}`,
`(q0_tilde,q1_tilde)={(0.9,0.95),(0.99,0.995),(0.999,0.9995),
(0.9999,0.99995)}`, and actual budget 200. For every row it scans all 199
positive integer allocations. At the six points with `q0_tilde>=0.999`, the
rounded paper allocation equals an exhaustive optimum. Ratio error decreases
strictly along every approach-to-one path.

The negative control reverses the allocation ratio. At
`(q0_tilde,q1_tilde)=(0.999,0.9995)`, it inflates the squared-width objective
by factors 4.784, 1.125, and 2.194 for the three `p_tilde` values.
