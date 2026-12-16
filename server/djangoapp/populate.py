from .models import CarMake, CarModel


def initiate():
    car_data = {
        "NISSAN": ["Pathfinder", "Qashqai", "XTRAIL"],
        "Mercedes": ["A-Class", "C-Class", "E-Class"],
        "Audi": ["A4", "A5", "A6"],
        "Kia": ["Sorrento", "Carnival", "Cerato"],
        "Toyota": ["Corolla", "Camry", "Kluger"],
    }

    dealer_id = 1

    for make_name, model_names in car_data.items():
        car_make, _ = CarMake.objects.get_or_create(
            name=make_name,
            defaults={"description": f"{make_name} vehicles"}
        )

        for model_name in model_names:
            CarModel.objects.get_or_create(
                car_make=car_make,
                name=model_name,
                defaults={
                    "dealer_id": dealer_id,
                    "type": "SUV",
                    "year": 2023,
                }
            )
            dealer_id += 1

    print("Car makes and models populated successfully.")
