# matrix-operations

This project provides a `Matrix` class for performing various matrix operations in Python.

## Matrix Class

The `Matrix` class supports a wide range of matrix operations, including basic arithmetic, advanced linear algebra functions, and utility methods.

### Initialization

```python
Matrix(rows: int, cols: int, data: Optional[list[list[float]]] = None)
```

Creates a matrix with the specified number of rows and columns. If `data` is not provided, initializes with zeros.

### Operations and Capabilities

#### Basic Arithmetic
- **Addition (`+`)**: Adds two matrices of the same dimensions.
- **Subtraction (`-`)**: Subtracts one matrix from another of the same dimensions.
- **Matrix Multiplication (`@`)**: Multiplies two matrices where the number of columns in the first equals the number of rows in the second.
- **Scalar Multiplication (`*`)**: Multiplies the matrix by a scalar (int or float).
- **Scalar Division (`/`)**: Divides the matrix by a scalar.

#### Linear Algebra Operations
- **Determinant**: Calculates the determinant of a square matrix.
- **Transpose**: Transposes the matrix (swaps rows and columns).
- **Inverse**: Computes the inverse of a square matrix.
- **Adjoint**: Computes the adjoint (transpose of the cofactor matrix).
- **Cofactor**: Computes the cofactor matrix.
- **Minor**: Computes the minor matrix.

#### Utility Methods
- **Submatrix**: Returns a submatrix by removing a specified row and column.
- **Equality (`==`)**: Checks if two matrices are equal.
- **String Representation**: Provides a readable string output of the matrix.

#### Method Details

- `minor() -> Matrix`: Returns the minor matrix.
- `cofactor() -> Matrix`: Returns the cofactor matrix.
- `adjoint() -> Matrix`: Returns the adjoint matrix.
- `invert()`: Inverts the matrix in place (modifies the original matrix).
- `get_inverse() -> Matrix`: Returns a new inverted matrix without modifying the original.
- `submatrix(row: int, col: int) -> Matrix`: Returns the submatrix after removing the specified row and column.
- `transpose()`: Transposes the matrix in place.
- `get_transpose() -> Matrix`: Returns a new transposed matrix.
- `determinant() -> float`: Computes the determinant (only for square matrices).
- `__add__(other: Matrix) -> Matrix`: Matrix addition.
- `__sub__(other: Matrix) -> Matrix`: Matrix subtraction.
- `__matmul__(other: Matrix) -> Matrix`: Matrix multiplication.
- `__mul__(other: int|float) -> Matrix`: Scalar multiplication.
- `__truediv__(other: int|float) -> Matrix`: Scalar division.
- `__eq__(other: object) -> bool`: Equality check.
- `from_instance(other: Matrix) -> Matrix`: Class method to create a copy of another matrix.

### Example Usage

```python
from matrix import Matrix

# Create a 3x3 matrix
A = Matrix(3, 3, [[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# Create identity matrix
I = Matrix(3, 3, [[1, 0, 0], [0, 1, 0], [0, 0, 1]])

# Subtract identity from A
B = A - I

# Get inverse of B
B_inv = B.get_inverse()

# Check if B @ B_inv equals identity
print(B @ B_inv == I)  # Should print True
```

### Requirements

- Python 3.x
- No external dependencies

### Notes

- All operations assume valid input dimensions where applicable.
- Determinant and inverse operations require square matrices.
- Matrix inversion raises a `RuntimeError` if the determinant is zero (matrix is singular).