"""
created 28/10/09 - DS

2D Vector class
"""

class Vector2D(object):
    def __init__(self, *values):
        self.__x = values[0]
        self.__y = values[1]
        
    def get_x(self):
        return self.__x
    
    def set_x(self, value):
        self.__x = value
        
    x = property(get_x, set_x)
        
    def get_y(self):
        return self.__y
    
    def set_y(self, value):
        self.__y = value
        
    y = property(get_y, set_y)
    
    def __repr__(self):
        """
        " * Vector2D String representation
        " *    @return: A string
        """
        return "2DVector(" + str(self.x) + ", " + str(self.y) + ")"
    
    def __eq__(self, other):
        """
        " * Vector2D Equality
        " *    @param other: A Vector2D object
        " *    @return: A boolean
        """
        return self.x == other.x and self.y == other.y

    def __add__(self, other):
        """
        " * Add two vectors together
        " *    @param other: A Vector2D object
        """
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        """
        " * Subtract other vector from self vector
        " *    @param other: A Vector2D object
        """
        return Vector2D(self.x - other.x, self.y - other.y)
    
    def __mul__(self, scalar):
        """
        " * Vector2D Scalar Multiplication
        " *    @param scalar: A numeric scalar
        " *    @return: A Vector2D object
        """
        return Vector2D(self.x * scalar, self.y * scalar)

    def dot(self, other):
        """
        " * Dot prodcut of two vectors
        " *     @param other: A Vector2D object
        """
        return (self.x * other.x) + (self.y * other.y)

    def vadd(self, *values):
        """
        " * add tuple to vector
        " *     @param other: tuple value
        """
        self.set_x(self.x + values[0])
        self.set_y(self.y + values[1])
        
    __rmul__ = __mul__
    """ Right mult. is equal to left mult. when dealing with scalar values. """
        

if __name__ == "__main__":
    pass
