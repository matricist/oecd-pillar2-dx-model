The notation shared by every document of the Taxing Rights Model.

- Matrices are bold uppercase, vectors bold lowercase and columns, scalars not bold. $\mathbf{1}_N$ is the vector of ones, $\mathbf{1}_{N\times N}$ the matrix of ones, $\mathbf{I}_N$ the identity. $\delta_{ij}$ is the Kronecker delta: 1 if $i=j$ and 0 otherwise.
- $\times$ is the matrix product and $\odot$ the element-wise product. Comparisons and the logical operations $\land$, $\lor$, $\neg$ are element-wise. In arithmetic a Boolean entry is 1 or 0.
- $\operatorname{diag}(\mathbf{v})$ is the diagonal matrix of a vector: $\operatorname{diag}(\mathbf{v})\times\mathbf{A}$ keeps the rows of $\mathbf{A}$ at which $\mathbf{v}$ is `True`, and $\mathbf{A}\times\operatorname{diag}(\mathbf{v})$ the columns. $\operatorname{diag}(\mathbf{A})$ of a square matrix keeps its diagonal and sets every other entry to zero.
- $[x]^{+}:=\max(x,0)$, and $x^{\dagger}:=1/x$ for $x>0$ and $0$ for $x=0$. Both apply element-wise, and $\dagger$ to the diagonal entries of a diagonal matrix.
- $f$, $g$ and $h$ are the ownership function, the unit-diagonal function and the ownership function with absorbing Parent Entities of [Ownership Interest](<Ownership Interest.md>).
