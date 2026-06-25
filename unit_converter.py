class Category:
    def __init__(self, name, units):
        self.name = name
        self.units = units

    def convert_metric_unit(self, initial_measurement, initial_unit, final_unit):
        final_measurement = (
            initial_measurement * self.units[initial_unit] / self.units[final_unit]
        )
        return final_measurement

    def convert_temperature(self, initial_measurement, initial_unit, final_unit):
        if initial_unit == "c" and final_unit == "k":
            final_measurement = initial_measurement + 273.15
        elif initial_unit == "k" and final_unit == "c":
            final_measurement = initial_measurement - 273.15
        elif initial_unit == final_unit:
            final_measurement = initial_measurement

        return final_measurement

    def convert_speed(self, initial_measurement, initial_unit, final_unit):
        if initial_unit == "km/h" and final_unit == "m/s":
            final_measurement = initial_measurement / 3.6
        elif initial_unit == "m/s" and final_unit == "km/h":
            final_measurement = initial_measurement * 3.6
        elif initial_unit == final_unit:
            final_measurement = initial_measurement

        return round(final_measurement, 2)


class Measurement:
    def __init__(self, measure, initial_unit, final_unit):
        self.measure = measure
        self.initial_unit = initial_unit
        self.final_unit = final_unit


class UnitConverter:
    def __init__(self):
        self.length = Category(
            "length",
            {
                "mm": 0.001,
                "cm": 0.01,
                "dm": 0.1,
                "m": 1,
                "dam": 10,
                "hm": 100,
                "km": 1000,
            },
        )
        self.weight = Category(
            "weight",
            {
                "mg": 0.001,
                "cg": 0.01,
                "dg": 0.1,
                "g": 1,
                "dag": 10,
                "hg": 100,
                "kg": 1000,
            },
        )
        self.temperature = Category("temperature", ["c", "k"])
        self.speed = Category("speed", ["km/h", "m/s"])

        self.measurement = Measurement(None, None, None)

    def run(self):
        self.introduce()
        while True:
            try:
                self.print_categories()
                self.get_category()
                self.get_measure()
                self.get_initial_unit()
                self.get_final_unit()
                self.convert_measure()

            except UserExit:
                self.exit()
                break

    def introduce(self):
        print(
            "Welcome to Denis' unit converter!\nPlease follow the instructions below. If you want to exit at any time, enter 'exit'.\n"
        )

    def print_categories(self):
        print("Choose one of these categories:\n")
        print("1. length")
        print("2. weight")
        print("3. temperature")
        print("4. speed")

    def get_validated_input(self, prompt, valid_options, errror_message="\nYou didn't enter a valid input, please try again: "):
        raw_input = input(prompt).lower().strip()

        while True:
            if raw_input == "exit":
                raise UserExit
            elif raw_input in valid_options:
                return raw_input
            else:
                raw_input = input(errror_message).lower().strip()

    def get_category(self):
        num = int(
            self.get_validated_input(
                "\nplease input 1-4: ",
                ["1", "2", "3", "4"],
            )
        )

        categories = {
            1: self.length,
            2: self.weight,
            3: self.temperature,
            4: self.speed,
        }

        self.current_category = categories[num]

    def get_measure(self):
        raw_measure = input(
            "\nPlease input the measurement (ex: 5, 67.67, 1000.478 etc.): "
        )

        while True:
            if raw_measure.lower() == "exit":
                raise UserExit

            try:
                measure = float(raw_measure)

                if measure < 0 and self.current_category.name != "temperature":
                    raw_measure = input(
                        "\nValue must be greater than or equal to 0. Please try again: "
                    )
                    continue
                self.measurement.measure = measure
                break

            except ValueError:
                raw_measure = input(
                    "\nYou didn't enter a valid input, please try again: "
                )

    def get_initial_unit(self):
        if isinstance(self.current_category.units, dict):
            current_category_units = self.current_category.units.keys()
        else:
            current_category_units = self.current_category.units

        initial_unit = self.get_validated_input(
            f"\nNow choose one of these initial units ({", ".join(current_category_units)}): ", current_category_units
        )

        # Validate temperature values after the initial unit is known.
        while True:
            if self.current_category.name != "temperature":
                break

            if self.measurement.measure >= 0:
                break

            if initial_unit == "k":
                print("\nKelvin values cannot be below 0. You must enter a different value.")  

            else:      
                if self.measurement.measure >= -273.15:
                    break
                print("\nCelsius values cannot be below -273.15. You must enter a different value.")

            self.get_measure()

        self.measurement.initial_unit = initial_unit

    def get_final_unit(self):
        if isinstance(self.current_category.units, dict):
            current_category_units = self.current_category.units.keys()
        else:
            current_category_units = self.current_category.units

        final_units = [unit for unit in current_category_units if unit != self.measurement.initial_unit]

        final_unit = self.get_validated_input(
            f"\nNow choose one of these final units: ({', '.join(final_units)}): ",
            current_category_units,
        )

        self.measurement.final_unit = final_unit

    def convert_measure(self):
        if self.current_category.name in ["length", "weight"]:
            final_measure = self.current_category.convert_metric_unit(
                self.measurement.measure,
                self.measurement.initial_unit,
                self.measurement.final_unit,
            )

        elif self.current_category.name == "temperature":
            final_measure = self.current_category.convert_temperature(
                self.measurement.measure,
                self.measurement.initial_unit,
                self.measurement.final_unit,
            )

        elif self.current_category.name == "speed":
            final_measure = self.current_category.convert_speed(
                self.measurement.measure,
                self.measurement.initial_unit,
                self.measurement.final_unit,
            )

        formatted_measure = f"{final_measure:,.6f}".rstrip("0").rstrip(".")

        print(f"\nCONVERSION = {formatted_measure} {self.measurement.final_unit}\n")

        return final_measure

    def exit(self):
        print("\nThank you for using Denis' unit converter!")


class UserExit(Exception):
    pass


if __name__ == "__main__":
    app = UnitConverter()
    app.run()
