import math

class ShapeCalculator:
    PI = math.pi

    @staticmethod
    def perimeter_square(length):
        return length * 4

    @staticmethod
    def perimeter_rectangle(length, width):
        return (length + width) * 2

    @staticmethod
    def perimeter_circle(radius):
        return 2 * ShapeCalculator.PI * radius

    @staticmethod
    def perimeter_triangle(base, length1, length2):
        return base + length1 + length2

    @staticmethod
    def area_square(length):
        return length ** 2

    @staticmethod
    def area_rectangle(length, width):
        return length * width

    @staticmethod
    def area_circle(radius):
        return ShapeCalculator.PI * radius ** 2

    @staticmethod
    def area_triangle(base, height):
        return 0.5 * base * height

    @staticmethod
    def volume_rectangular_prism(length, width, height):
        return length * width * height

    @staticmethod
    def volume_cylinder(radius, height):
        return ShapeCalculator.PI * radius ** 2 * height

    @staticmethod
    def volume_sphere(radius):
        return (4/3) * ShapeCalculator.PI * radius ** 3

    @staticmethod
    def volume_tetrahedron(length):
        return (length ** 3) / (6 * math.sqrt(2))

    @staticmethod
    def surface_area_rectangular_prism(length, width, height):
        return 2 * (length * width + width * height + height * length)

    @staticmethod
    def surface_area_cylinder(radius, height):
        return 2 * ShapeCalculator.PI * radius ** 2 + (2 * ShapeCalculator.PI * radius * height)

    @staticmethod
    def surface_area_sphere(radius):
        return 4 * ShapeCalculator.PI * radius ** 2

    @staticmethod
    def surface_area_tetrahedron(length):
        return (math.sqrt(3) * length ** 2)

def main():
    print("Welcome to the Shape Calculator!")
    while True:
        print("\nSelect a calculation method:")
        print("1. Perimeter")
        print("2. Area")
        print("3. Volume")
        print("4. Surface Area")
        print("5. Exit")

        method_choice = input("Enter your choice (1-5): ")

        if method_choice == '5':
            print("Exiting the calculator. Goodbye!")
            break

        if method_choice == '1':  # Perimeter
            print("\nSelect a shape for Perimeter:")
            print("1. Square")
            print("2. Rectangle")
            print("3. Circle")
            print("4. Triangle")
            shape_choice = input("Enter your choice (1-4): ")

            if shape_choice == '1':
                length = float(input("Enter the length of the square: "))
                print("Perimeter of Square:", ShapeCalculator.perimeter_square(length))
            elif shape_choice == '2':
                length = float(input("Enter the length: "))
                width = float(input("Enter the width: "))
                print("Perimeter of Rectangle:", ShapeCalculator.perimeter_rectangle(length, width))
            elif shape_choice == '3':
                radius = float(input("Enter the radius: "))
                print("Perimeter of Circle:", ShapeCalculator.perimeter_circle(radius))
            elif shape_choice == '4':
                base = float(input("Enter the base: "))
                length1 = float(input("Enter the length 1: "))
                length2 = float(input("Enter the length 2: "))
                print("Perimeter of Triangle:", ShapeCalculator.perimeter_triangle(base, length1, length2))
            else:
                print("Invalid shape choice.")

        elif method_choice == '2':  # Area
            print("\nSelect a shape for Area:")
            print("1. Square")
            print("2. Rectangle")
            print("3. Circle")
            print("4. Triangle")
            shape_choice = input("Enter your choice (1-4): ")

            if shape_choice == '1':
                length = float(input("Enter the length of the square: "))
                print("Area of Square:", ShapeCalculator.area_square(length))
            elif shape_choice == '2':
                length = float(input("Enter the length: "))
                width = float(input("Enter the width: "))
                print("Area of Rectangle:", ShapeCalculator.area_rectangle(length, width))
            elif shape_choice == '3':
                radius = float(input("Enter the radius: "))
                print("Area of Circle:", ShapeCalculator.area_circle(radius))
            elif shape_choice == '4':
                base = float(input("Enter the base: "))
                height = float(input("Enter the height: "))
                print("Area of Triangle:", ShapeCalculator.area_triangle(base, height))
            else:
                print("Invalid shape choice.")

        elif method_choice == '3':  # Volume
            print("\nSelect a shape for Volume:")
            print("1. Rectangular Prism")
            print("2. Cylinder")
            print("3. Sphere")
            print("4. Tetrahedron")
            shape_choice = input("Enter your choice (1-4): ")

            if shape_choice == '1':
                length = float(input("Enter the length: "))
                width = float(input("Enter the width: "))
                height = float(input("Enter the height: "))
                print("Volume of Rectangular Prism:", ShapeCalculator.volume_rectangular_prism(length, width, height))
            elif shape_choice == '2':
                radius = float(input("Enter the radius: "))
                height = float(input("Enter the height: "))
                print("Volume of Cylinder:", ShapeCalculator.volume_cylinder(radius, height))
            elif shape_choice == '3':
                radius = float(input("Enter the radius: "))
                print("Volume of Sphere:", ShapeCalculator.volume_sphere(radius))
            elif shape_choice == '4':
                length = float(input("Enter the length of the tetrahedron: "))
                print("Volume of Tetrahedron:", ShapeCalculator.volume_tetrahedron(length))
            else:
                print("Invalid shape choice.")

        elif method_choice == '4':  # Surface Area
            print("\nSelect a shape for Surface Area:")
            print("1. Rectangular Prism")
            print("2. Cylinder")
            print("3. Sphere")
            print("4. Tetrahedron")
            shape_choice = input("Enter your choice (1-4): ")

            if shape_choice == '1':
                length = float(input("Enter the length: "))
                width = float(input("Enter the width: "))
                height = float(input("Enter the height: "))
                print("Surface Area of Rectangular Prism:", ShapeCalculator.surface_area_rectangular_prism(length, width, height))
            elif shape_choice == '2':
                radius = float(input("Enter the radius: "))
                height = float(input("Enter the height: "))
                print("Surface Area of Cylinder:", ShapeCalculator.surface_area_cylinder(radius, height))
            elif shape_choice == '3':
                radius = float(input("Enter the radius: "))
                print("Surface Area of Sphere:", ShapeCalculator.surface_area_sphere(radius))
            elif shape_choice == '4':
                length = float(input("Enter the length of the tetrahedron: "))
                print("Surface Area of Tetrahedron:", ShapeCalculator.surface_area_tetrahedron(length))
            else:
                print("Invalid shape choice.")

        else:
            print("Invalid method choice. Please try again.")

if __name__ == "__main__":
    main()
