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

    def recommend_cars(self, brand=None, price_range=None, car_type=None, fuel_type=None):
        recommended_cars = []

        for brand_name, cars in self.cars.items():
            if brand and brand_name != brand:
                continue

            for car in cars:
                if price_range and not (price_range[0] <= car["Price"] <= price_range[1]):
                    continue
                if car_type and car["Type"] != car_type:
                    continue
                if fuel_type and car["Fuel"] != fuel_type:
                    continue

                recommended_cars.append(car)

        return recommended_cars

class CarRecommendationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Car Recommendation System")

        self.system = CarRecommendationSystem()

        # Create and place widgets
        self.create_widgets()

    def create_widgets(self):
        # Brand
        self.brand_label = tk.Label(self.root, text="Select Brand:")
        self.brand_label.grid(row=0, column=0)
        self.brand_options = tk.StringVar(value="Toyota")
        self.brand_menu = tk.OptionMenu(self.root, self.brand_options, *self.system.cars.keys())
        self.brand_menu.grid(row=0, column=1)

        # Price Range
        self.price_label = tk.Label(self.root, text="Select Price Range:")
        self.price_label.grid(row=1, column=0)
        self.price_options = tk.StringVar(value="700000-1500000")
        self.price_menu = tk.OptionMenu(self.root, self.price_options, "700000-1500000", "1500000-2500000", "2500000-3500000")
        self.price_menu.grid(row=1, column=1)

        # Car Type
        self.car_type_label = tk.Label(self.root, text="Select Car Type:")
        self.car_type_label.grid(row=2, column=0)
        self.car_type_options = tk.StringVar(value="SUV")
        self.car_type_menu = tk.OptionMenu(self.root, self.car_type_options, 
            "SUV", "Sedan", "Hatchback", "Pickup", "Coupe", "Convertible", "Van", "Crossover", "Wagon", "MPV")
        self.car_type_menu.grid(row=2, column=1)

        # Engine Type
        self.fuel_label = tk.Label(self.root, text="Select Engine Type:")
        self.fuel_label.grid(row=3, column=0)
        self.fuel_options = tk.StringVar(value="Petrol")
        self.fuel_menu = tk.OptionMenu(self.root, self.fuel_options, "Petrol", "Diesel", "Electric", "Hybrid")
        self.fuel_menu.grid(row=3, column=1)

        # Recommend Button
        self.recommend_button = tk.Button(self.root, text="Recommend Cars", command=self.get_recommendations)
        self.recommend_button.grid(row=4, column=0, columnspan=2)

        # Recommendations Display
        self.recommendations_text = tk.Text(self.root, width=70, height=15)
        self.recommendations_text.grid(row=5, column=0, columnspan=2)

    def get_recommendations(self):
        # Collect data from the GUI
        brand = self.brand_options.get()
        price_range_str = self.price_options.get()
        car_type = self.car_type_options.get()
        fuel_type = self.fuel_options.get()

        # Convert price range to tuple
        price_range = tuple(map(int, price_range_str.split('-')))

        # Get recommended cars
        recommendations = self.system.recommend_cars(
            brand=brand,
            price_range=price_range,
            car_type=car_type,
            fuel_type=fuel_type
        )

        # Clear previous recommendations
        self.recommendations_text.delete(1.0, tk.END)

        # Display the recommendations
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
                    f"Color: {car['Colors']}\n\n"  # Display Colors
                )
        else:
            self.recommendations_text.insert(tk.END, "No cars found matching the criteria.\n")

if __name__ == "__main__":
    root = tk.Tk()
    app = CarRecommendationApp(root)
    root.mainloop()
