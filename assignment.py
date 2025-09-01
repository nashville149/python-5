# Part 1: Design Your Own Class

class Book:
    """A class to represent a book."""

    def __init__(self, title, author, pages):
        """Initializes a Book object."""
        self.title = title
        self.author = author
        self.pages = pages

    def display_info(self):
        """Prints the book's information."""
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Pages: {self.pages}")

class FictionBook(Book):
    """A class to represent a fiction book."""

    def __init__(self, title, author, pages, genre):
        """Initializes a FictionBook object."""
        super().__init__(title, author, pages)
        self.genre = genre

    def display_info(self):
        """Prints the fiction book's information."""
        super().display_info()
        print(f"Genre: {self.genre}")

# Example Usage for Part 1
print("--- Part 1: Book and FictionBook Classes ---")
my_book = Book("The Pragmatic Programmer", "Andrew Hunt and David Thomas", 320)
my_book.display_info()

print("\n--- Fiction Book ---")
my_fiction_book = FictionBook("Dune", "Frank Herbert", 412, "Science Fiction")
my_fiction_book.display_info()

# Part 2: Polymorphism Challenge

class Vehicle:
    """A class to represent a vehicle."""

    def move(self):
        """Prints a generic movement message."""
        print("Moving")

class Car(Vehicle):
    """A class to represent a car."""

    def move(self):
        """Prints the car's movement message."""
        print("Driving 🚗")

class Plane(Vehicle):
    """A class to represent a plane."""

    def move(self):
        """Prints the plane's movement message."""
        print("Flying ✈️")

# Example Usage for Part 2
print("\n--- Part 2: Polymorphism with Vehicles ---")
my_vehicle = Vehicle()
my_car = Car()
my_plane = Plane()

my_vehicle.move()
my_car.move()
my_plane.move()


