import math
from typing import Union

class GeometryError(Exception):
    pass

class InvalidRadiusError(GeometryError):
    pass

class InvalidTriangleError(GeometryError):
    pass

class GeometryCalculator:
    @staticmethod
    def calculate_circle_area(radius: Union[int, float]) -> float:
        if radius < 0:
            raise InvalidRadiusError("Радиус не может быть отрицательным")
        return math.pi * radius ** 2

    @staticmethod
    def calculate_triangle_area(a: Union[int, float], 
                               b: Union[int, float], 
                               c: Union[int, float]) -> float:
      
        if a <= 0 or b <= 0 or c <= 0:
            raise InvalidTriangleError("Стороны должны быть положительными")
        
        if (a + b <= c) or (a + c <= b) or (b + c <= a):
            raise InvalidTriangleError("Стороны не образуют треугольник")
        
        p = (a + b + c) / 2
        return math.sqrt(p * (p - a) * (p - b) * (p - c))

if __name__ == "__main__":
    try:
        circle_area = GeometryCalculator.calculate_circle_area(5)
        print(f"Площадь круга: {circle_area:.2f}")

        triangle_area = GeometryCalculator.calculate_triangle_area(3, 4, 5)
        print(f"Площадь треугольника: {triangle_area:.2f}")

    except GeometryError as e:
        print(f"Ошибка: {str(e)}")
