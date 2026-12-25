# Linear Combination

A linear combination builds a new vector by scaling several vectors and adding their contributions. A colour mixture, for instance, can be described by the amount of each source colour and the contribution that source makes to every channel.

## One coefficient belongs to a whole row

Suppose two rows are $v_1=(2,1,0)$ and $v_2=(0,1,3)$. Their coefficients are 2 and $-1$. The first row contributes $(4,2,0)$ and the second contributes $(0,-1,-3)$.

$$
w=2v_1-v_2=(4,1,-3)
$$

The second coordinate receives a contribution from both rows. The negative coefficient subtracts the entire second vector, including its third coordinate.

For $k$ rows with $n$ coordinates each, there are $k$ coefficients and the resulting vector $w$ has $n$ coordinates. A rectangular example makes the two roles easier to see.

## Which vectors can be reached

The set of all possible linear combinations is called the **span** of the rows. Two nonparallel vectors in three dimensions span a plane through the origin. Changing their coefficients moves the result around that plane.

The coefficients can be negative or zero and need not sum to one. A zero coefficient removes a row's contribution. Setting one coefficient to one and all others to zero recovers the corresponding row exactly.

## Common mistakes to avoid

- **Scaling columns** assigns weights to coordinates instead of source vectors.
- **Dividing by the number of rows** changes the magnitude of the requested combination.
- **Normalizing the result** discards information carried by the coefficients.