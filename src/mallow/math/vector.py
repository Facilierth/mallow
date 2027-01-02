from __future__ import annotations
from math import isclose, sqrt
from numbers import Real

class Vector:
    """
    A class representing a 2D vector with x and y components.
    """
    x: float
    y: float

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def length(self) -> float:
        """
        Calculate the length (magnitude) of the vector.

        Returns:
            The length of the vector as a float.
        """
        return sqrt((self.x ** 2) + (self.y ** 2))

    def getUnitVector(self) -> Vector:
        """
        Calculate the unit vector (normalized vector) of this vector.

        Returns:
            A new Vector instance representing the unit vector.
        """
        return self / self.length()

    def dotProduct(self, other: Vector) -> float:
        """
        Calculate the dot product of this vector with another vector.

        Args:
            other: another Vector instance to calculate the dot product with.

        Returns:
            The dot product as a float.
        """
        return self.x * other.x + self.y * other.y

    # Mathematical operators
    def __add__(self, other) -> Vector:
        """
        Add this vector to another vector.
        """
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other) -> Vector:
        """
        Subtract another vector from this vector.
        """
        return Vector(self.x - other.x, self.y - other.y)
    
    def __mul__(self, other: object) -> Vector:
        """
        Multiply this vector by a scalar (real number).
        """
        if isinstance(other, Vector):
            raise TypeError("Vector-vector multiplication is not supported")
        if isinstance(other, Real) and not isinstance(other, bool):
            return Vector(self.x * other, self.y * other)
        return NotImplemented

    def __rmul__(self, other: object) -> Vector:
        return self.__mul__(other)

    def __truediv__(self, other):
        """
        Divide this vector by a scalar (real number).
        """
        if isinstance(other, Real) and not isinstance(other, bool):
            return Vector(self.x / other, self.y / other)
        return NotImplemented

    def __floordiv__(self, other):
        """
        Perform floor division of this vector by a scalar (real number).
        """
        if isinstance(other, Real) and not isinstance(other, bool):
            return Vector(self.x // other, self.y // other)
        return NotImplemented

    # Logical
    def __eq__(self, other) -> bool:
        """
        Check if this vector is equal to another vector.
        """
        return isclose(self.x, other.x) and isclose(self.y, other.y)

    # String-representation
    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    # Getters and setters
    def __iter__(self):
        """
        Allow unpacking of the vector into its components.
        """
        yield self.x
        yield self.y

    def __getitem__(self, index: int) -> float:
        """
        Get the value of a component by its index.
        """
        if index == 0:
            return self.x
        elif index == 1:
            return self.y
        else:
            raise IndexError("Vector only has two components: x and y.")

    def __setitem__(self, index: int, value: float) -> None:
        """
        Set the value of a component by its index.
        """
        if index == 0:
            self.x = value
        elif index == 1:
            self.y = value
        else:
            raise IndexError("Vector only has two components: x and y.")
