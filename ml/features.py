BASE_FEATURES = [
    "pregnancies",
    "glucose",
    "blood_pressure",
    "skin_thickness",
    "insulin",
    "bmi",
    "diabetes_pedigree_function",
    "age",
    "physical_activity_level",
    "cholesterol",
]

ENGINEERED_FEATURES = ["glucose_bmi_index", "age_bmi_index", "metabolic_load"]
ALL_FEATURES = BASE_FEATURES + ENGINEERED_FEATURES


def add_engineered_features(frame):
    data = frame.copy()
    data["glucose_bmi_index"] = data["glucose"] * data["bmi"] / 100
    data["age_bmi_index"] = data["age"] * data["bmi"] / 100
    data["metabolic_load"] = (data["glucose"] / 100) + (data["cholesterol"] / 200) + (data["bmi"] / 30) - (data["physical_activity_level"] / 10)
    return data

