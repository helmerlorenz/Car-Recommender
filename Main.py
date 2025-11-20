import tkinter as tk
from brands.toyota import toyota_cars
from brands.honda import honda_cars
from brands.ford import ford_cars
from brands.isuzu import isuzu_cars
from brands.mazda import mazda_cars
from brands.nissan import nissan_cars
from brands.geely import geely_cars
from brands.chery import chery_cars
from brands.byd import byd_cars
from brands.suzuki import suzuki_cars
from brands.chevrolet import chevrolet_cars
from brands.subaru import subaru_cars
from brands.changan import changan_cars
from brands.foton import foton_cars

class CarRecommendationSystem:
    def __init__(self):
        self.cars = {
            "Toyota": toyota_cars,
            "Honda": honda_cars,
            "Ford": ford_cars,
            "Isuzu": isuzu_cars,
            "Mazda": mazda_cars,
            "Nissan": nissan_cars,
            "Geely": geely_cars,
            "Chery": chery_cars,
            "BYD": byd_cars,
            "Suzuki": suzuki_cars,
            "Chevrolet": chevrolet_cars,
            "Subaru": subaru_cars,
            "Changan": changan_cars,
            "Foton": foton_cars
        }

    def hash_based_search(self, brand=None, price_range=None, car_type=None, fuel_type=None):
        recommended_cars = []

        hash_map = {}
        for brand_name, cars in self.cars.items():
            for car in cars:
                key = (brand_name, car["Type"], car["Fuel"])
                if key not in hash_map:
                    hash_map[key] = []
                hash_map[key].append(car)

        
        for key, car_list in hash_map.items():
            b, t, f = key
            if ((not brand or b == brand) and
                (not car_type or t == car_type) and
                (not fuel_type or f == fuel_type)):
                for car in car_list:
                    if not price_range or (price_range[0] <= car["Price"] <= price_range[1]):
                        recommended_cars.append(car)

        return recommended_cars

class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Car Recommendation and Filtering System")
        self.system = CarRecommendationSystem()

        
        self.create_start_menu()

    def create_start_menu(self):
        """Create the Start Menu with two options."""
        self.title_label = tk.Label(self.root, text="Car Recommendation and Filtering System", font=("Arial", 16))
        self.title_label.pack(pady=10)

        self.recommend_button = tk.Button(self.root, text="Car Recommendation System", command=self.open_recommendation_system, width=30, height=2)
        self.recommend_button.pack(pady=5)

        self.filtering_button = tk.Button(self.root, text="Filtering System", command=self.open_filtering_system, width=30, height=2)
        self.filtering_button.pack(pady=5)

    def open_recommendation_system(self):
        """Navigate to the Car Recommendation System."""
        self.clear_window()
        RecommendationSystem(self.root, self.system, self.return_to_start_menu)

    def open_filtering_system(self):
        """Navigate to the Filtering System."""
        self.clear_window()
        FilteringSystem(self.root, self.system, self.return_to_start_menu)

    def clear_window(self):
        """Clear all widgets in the current window."""
        for widget in self.root.winfo_children():
            widget.destroy()

    def return_to_start_menu(self):
        """Return to the Start Menu."""
        self.clear_window()
        self.create_start_menu()

class RecommendationSystem:
    def __init__(self, root, system, return_callback):
        self.root = root
        self.system = system
        self.return_callback = return_callback

        
        self.create_widgets()

    def create_widgets(self):
        self.title_label = tk.Label(self.root, text="Car Recommendation System", font=("Arial", 16))
        self.title_label.grid(row=0, column=0, columnspan=2, pady=10)

        # Brand Selector
        self.brand_label = tk.Label(self.root, text="Select Brand:")
        self.brand_label.grid(row=1, column=0)
        self.brand_options = tk.StringVar(value="Toyota")
        self.brand_menu = tk.OptionMenu(self.root, self.brand_options, *self.system.cars.keys())
        self.brand_menu.grid(row=1, column=1)

        # Price Range
        self.price_label = tk.Label(self.root, text="Select Price Range:")
        self.price_label.grid(row=2, column=0)
        self.price_options = tk.StringVar(value="700000-1500000")
        self.price_menu = tk.OptionMenu(self.root, self.price_options, "700000-1500000", "1500000-2500000", "2500000-3500000")
        self.price_menu.grid(row=2, column=1)

        # Car Type
        self.car_type_label = tk.Label(self.root, text="Select Car Type:")
        self.car_type_label.grid(row=3, column=0)
        self.car_type_options = tk.StringVar(value="SUV")
        self.car_type_menu = tk.OptionMenu(self.root, self.car_type_options, 
                                           "SUV", "Sedan", "Hatchback", "Pickup", "Coupe", 
                                           "Convertible", "Van", "Crossover", "Wagon", "MPV")
        self.car_type_menu.grid(row=3, column=1)

        # Engine Type
        self.fuel_label = tk.Label(self.root, text="Select Engine Type:")
        self.fuel_label.grid(row=4, column=0)
        self.fuel_options = tk.StringVar(value="Petrol")
        self.fuel_menu = tk.OptionMenu(self.root, self.fuel_options, "Petrol", "Diesel", "Electric", "Hybrid")
        self.fuel_menu.grid(row=4, column=1)

        # Recommend Button
        self.recommend_button = tk.Button(self.root, text="Recommend Cars", command=self.get_recommendations)
        self.recommend_button.grid(row=5, column=0, columnspan=2)

        # Recommendations Display
        self.recommendations_text = tk.Text(self.root, width=70, height=15)
        self.recommendations_text.grid(row=6, column=0, columnspan=2)

        # Back Button
        self.back_button = tk.Button(self.root, text="Back to Start Menu", command=self.return_callback)
        self.back_button.grid(row=7, column=0, columnspan=2, pady=10)

    def get_recommendations(self):
        # Collect data from GUI
        brand = self.brand_options.get()
        price_range_str = self.price_options.get()
        car_type = self.car_type_options.get()
        fuel_type = self.fuel_options.get()

        # Convert price range to a tuple
        price_range = tuple(map(int, price_range_str.split('-')))

        # Get recommendations using hash-based search
        recommendations = self.system.hash_based_search(
            brand=brand,
            price_range=price_range,
            car_type=car_type,
            fuel_type=fuel_type
        )

        # Clear previous results
        self.recommendations_text.delete(1.0, tk.END)

        # Display recommendations
        if recommendations:
            for car in recommendations:
                self.recommendations_text.insert(
                    tk.END,
                    f"Model: {car['Model']}\n"
                    f"Type: {car['Type']}\n"
                    f"Price: {car['Price']} PHP\n"
                    f"Horsepower: {car['Horsepower']} HP\n"
                    f"Fuel: {car['Fuel']}\n"
                    f"Drive Mode: {car['Drive Mode']}\n"
                    f"Colors: {', '.join(car['Colors'])}\n\n"
                )
        else:
            self.recommendations_text.insert(tk.END, "No cars found matching the criteria.\n")

class FilteringSystem:
    def __init__(self, root, system, return_callback):
        self.root = root
        self.system = system
        self.return_callback = return_callback

        
        self.create_widgets()

    def create_widgets(self):
        self.title_label = tk.Label(self.root, text="Car Filtering System", font=("Arial", 16))
        self.title_label.grid(row=0, column=0, columnspan=2, pady=10)

        # Brand Selector
        self.brand_label = tk.Label(self.root, text="Select Brand:")
        self.brand_label.grid(row=1, column=0)
        self.brand_options = tk.StringVar(value="Toyota")
        self.brand_menu = tk.OptionMenu(self.root, self.brand_options, *self.system.cars.keys())
        self.brand_menu.grid(row=1, column=1)

        # Engine Type Selector
        self.engine_label = tk.Label(self.root, text="Select Engine Type:")
        self.engine_label.grid(row=2, column=0)
        self.engine_options = tk.StringVar(value="Petrol")
        self.engine_menu = tk.OptionMenu(self.root, self.engine_options, "Petrol", "Diesel", "Electric", "Hybrid")
        self.engine_menu.grid(row=2, column=1)

        # Car Type Selector
        self.car_type_label = tk.Label(self.root, text="Select Car Type:")
        self.car_type_label.grid(row=3, column=0)
        self.car_type_options = tk.StringVar(value="SUV")
        self.car_type_menu = tk.OptionMenu(self.root, self.car_type_options, 
                                           "SUV", "Sedan", "Hatchback", "Pickup", "Coupe", 
                                           "Convertible", "Van", "Crossover", "Wagon", "MPV")
        self.car_type_menu.grid(row=3, column=1)

        # Filter by Price Button
        self.filter_price_button = tk.Button(self.root, text="Filter by Price", command=self.filter_by_price)
        self.filter_price_button.grid(row=4, column=0, columnspan=2, pady=5)

        # Filter by Engine Type Button
        self.filter_engine_button = tk.Button(self.root, text="Filter by Engine Type", command=self.filter_by_engine_type)
        self.filter_engine_button.grid(row=5, column=0, columnspan=2, pady=5)

        # Filter by Car Type Button
        self.filter_car_type_button = tk.Button(self.root, text="Filter by Car Type", command=self.filter_by_car_type)
        self.filter_car_type_button.grid(row=6, column=0, columnspan=2, pady=5)

        # Results Display
        self.results_text = tk.Text(self.root, width=70, height=15)
        self.results_text.grid(row=7, column=0, columnspan=2, pady=10)

        # Back Button
        self.back_button = tk.Button(self.root, text="Back to Start Menu", command=self.return_callback)
        self.back_button.grid(row=8, column=0, columnspan=2, pady=10)

    def filter_by_price(self):
        """Filter cars by price under the selected brand."""
        self.results_text.delete(1.0, tk.END)
        brand = self.brand_options.get()

        # Retrieve cars from the selected brand
        brand_cars = self.system.cars.get(brand, [])

        if not brand_cars:
            self.results_text.insert(tk.END, "No cars found under the selected brand.\n")
            return

        # Sort cars by price in ascending order
        sorted_cars = sorted(brand_cars, key=lambda car: car["Price"])

        # Display cars
        self.display_cars(sorted_cars)

    def filter_by_engine_type(self):
        """Filter cars by engine type under the selected brand."""
        self.results_text.delete(1.0, tk.END)
        brand = self.brand_options.get()
        engine_type = self.engine_options.get()

        # Retrieve cars from the selected brand
        brand_cars = self.system.cars.get(brand, [])

        if not brand_cars:
            self.results_text.insert(tk.END, "No cars found under the selected brand.\n")
            return

        # Filter cars by engine type
        filtered_cars = [car for car in brand_cars if car["Fuel"].lower() == engine_type.lower()]

        # Display cars
        self.display_cars(filtered_cars)

    def filter_by_car_type(self):
        """Filter cars by car type under the selected brand."""
        self.results_text.delete(1.0, tk.END)
        brand = self.brand_options.get()
        car_type = self.car_type_options.get()

        # Retrieve cars from the selected brand
        brand_cars = self.system.cars.get(brand, [])

        if not brand_cars:
            self.results_text.insert(tk.END, "No cars found under the selected brand.\n")
            return

        # Filter cars by car type
        filtered_cars = [car for car in brand_cars if car["Type"].lower() == car_type.lower()]

        # Display cars
        self.display_cars(filtered_cars)

    def display_cars(self, cars):
        """Display the list of cars."""
        if not cars:
            self.results_text.insert(tk.END, "No cars match the specified criteria.\n")
            return

        for car in cars:
            self.results_text.insert(
                tk.END,
                f"Model: {car['Model']}\n"
                f"Type: {car['Type']}\n"
                f"Price: {car['Price']} PHP\n"
                f"Horsepower: {car['Horsepower']} HP\n"
                f"Fuel: {car['Fuel']}\n"
                f"Drive Mode: {car['Drive Mode']}\n"
                f"Colors: {', '.join(car['Colors'])}\n\n"
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()
