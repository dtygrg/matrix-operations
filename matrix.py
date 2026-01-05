from typing import Optional
from copy import deepcopy

class Matrix:
    def __init__(self, rows: int, cols: int, data: Optional[list[list[float]]]=None):
        self.rows = rows
        self.cols = cols

        if data is None:
            self.data = [[0.0] * cols for _ in range(rows)]
        else:
            if len(data) != rows:
                raise ValueError("incorrect number of rows")
            for r in range(rows):
                if len(data[r]) != cols:
                    raise ValueError("incorrect number of columns")
            self.data = data

    def minor(self) -> 'Matrix':
        minor_data = [[self.submatrix(r, c).determinant() for c in range(self.cols)] for r in range(self.rows)]
        minor = Matrix(self.rows, self.cols, minor_data)
        return minor

    def cofactor(self) -> 'Matrix':
        result = self.minor()
        for r in range(self.rows):
            for c in range(self.cols):
                if (r + c) % 2 == 1:
                    result.data[r][c] *= -1
        return result
    
    def adjoint(self) -> 'Matrix':
        result = self.cofactor()
        result.transpose()
        return result

    def invert(self):
        determinant = self.determinant()
        if determinant == 0:
            raise RuntimeError
        self.data = deepcopy((self.adjoint() / determinant).data)
        
    def submatrix(self, row: int, col: int) -> 'Matrix':
        if row < 0 or col < 0 or row >= self.rows or col >= self.cols:
            raise ValueError
        submatrix_data = [[self.data[r][c] for c in range(self.cols) if c != col] for r in range(self.rows) if r != row]
        submatrix = Matrix(self.rows - 1, self.cols - 1, submatrix_data)
        return submatrix

    def get_inverse(self) -> 'Matrix':
        result = Matrix.from_instance(self)
        result.invert()
        return result

    def transpose(self):
        data = [[self.data[r][c] for r in range(self.rows)] for c in range(self.cols)]
        self.data = data
        self.rows, self.cols = self.cols, self.rows

    def get_transpose(self) -> 'Matrix':
        result = Matrix.from_instance(self)
        result.transpose()
        return result

    def determinant(self) -> float:
        if self.rows != self.cols:
            raise ValueError
        if self.rows == 0:
            raise RuntimeError
        if self.rows == 1:
            return self.data[0][0]
        result = 0
        for r in range(self.rows):
            minor = self.submatrix(r, 0).determinant()
            if r % 2 == 0:
                result += minor * self.data[r][0]
            else:
                result -= minor * self.data[r][0]
        return result

    def __add__(self, other: 'Matrix') -> 'Matrix':
        if not isinstance(other, Matrix):
            raise TypeError

        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("matrices must have same dimensions for addition")
        result = Matrix.from_instance(self)
        for i in range(self.rows):
            for j in range(self.cols):
                result.data[i][j] += other.data[i][j]
        return result

    def __sub__(self, other: 'Matrix') -> 'Matrix':
        return self.__add__(other * -1)

    def __matmul__(self, other: 'Matrix') -> 'Matrix':
        if not isinstance(other, Matrix):
            raise TypeError

        if self.cols != other.rows:
            raise ValueError("matrix multiplication requires compatible dimensions")
        result = Matrix(self.rows, other.cols)
        for i in range(self.rows):
            for j in range(other.cols):
                for k in range(self.cols):
                    result.data[i][j] += self.data[i][k] * other.data[k][j]
        return result

    def __mul__(self, other: int|float) -> 'Matrix':
        if not isinstance(other, (int, float)):
            raise TypeError

        result = Matrix.from_instance(self)
        for i in range(self.rows):
            for j in range(self.cols):
                result.data[i][j] *= other
        return result

    def __rmul__(self, other: int|float) -> 'Matrix':
        return self.__mul__(other)

    def __truediv__(self, other: int|float) -> 'Matrix':
        return self.__mul__(1 / other)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Matrix):
            raise TypeError
        if self.rows != other.rows or self.cols != other.cols:
            return False
        for r in range(self.rows):
            for c in range(self.cols):
                if self.data[r][c] != other.data[r][c]:
                    return False
        return True

    @classmethod
    def from_instance(cls, other: 'Matrix') -> 'Matrix':
        return cls(other.rows, other.cols, deepcopy(other.data))

    def __repr__(self) -> str:
        result = ""
        for r in range(self.rows):
            result += str(self.data[r]) + "\n"
        return result

if __name__ == "__main__":
    A = Matrix(3, 3, [[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    I = Matrix(3, 3, [[1, 0, 0], [0, 1, 0], [0, 0, 1]])
    B = A - I
    print(B)
    B_inv = B.get_inverse()
    print(B @ B_inv == I)