# Outer Product

An outer product records every pairing between two vectors. If one vector holds the number of units sold at each store and the other holds several possible unit prices, the outer product shows the revenue for each store under each price.

## Each vector supplies one axis

Let $u=(2,5)$ represent the quantities and $v=(1,3,4)$ the prices. There are two stores and three prices, giving six combinations.

$$
M=\begin{pmatrix}
2&6&8\\
5&15&20
\end{pmatrix}
$$

Row two is five times the price vector. Column three is four times the quantity vector. The value 15 in the second row and second column comes from five units at a price of three.

For lengths $m$ and $n$, the result has shape $m\times n$. Unequal lengths are natural because the axes describe different things.

## Why the rows are related

Every row is a scaled copy of $v$. If both vectors are nonzero, a single direction therefore describes all the rows. This is called a **rank-one matrix**. Later, low-rank approximation will combine several matrices of this form to represent more complicated patterns.

A zero in $u$ clears an entire row. A zero in $v$ clears an entire column. If either vector is entirely zero, every entry in the table vanishes.

## Common mistakes to avoid

- **Pairing only equal positions** leaves out most combinations.
- **Adding the products** collapses the table and loses the two axes.
- **Reversing the inputs** transposes the table, which can be hard to spot when both vectors have equal length.