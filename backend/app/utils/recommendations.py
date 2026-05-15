def build_recommendations(inputs: dict, probability: float, risk_category: str) -> list[str]:
    recommendations: list[str] = []
    if inputs["glucose"] >= 140:
        recommendations.append("Prioritize low-glycemic meals, reduce refined sugars, and schedule fasting glucose or HbA1c testing.")
    else:
        recommendations.append("Maintain balanced meals with fiber-rich carbohydrates, lean protein, and regular meal timing.")
    if inputs["bmi"] >= 30:
        recommendations.append("Aim for gradual weight reduction through a clinician-approved nutrition and activity plan.")
    elif inputs["bmi"] >= 25:
        recommendations.append("Target modest weight optimization with portion control and weekly activity goals.")
    if inputs["physical_activity_level"] < 4:
        recommendations.append("Build toward at least 150 minutes of moderate aerobic activity each week, as medically appropriate.")
    else:
        recommendations.append("Continue regular physical activity and include resistance training two days per week if cleared.")
    if inputs["cholesterol"] >= 200:
        recommendations.append("Discuss lipid screening, dietary fat quality, and cardiovascular risk management with a clinician.")
    recommendations.append("Stay hydrated, sleep consistently, and monitor symptoms such as excessive thirst, fatigue, or blurred vision.")
    if probability >= 0.5 or risk_category == "High Risk":
        recommendations.append("Book a medical consultation for confirmatory diagnostic testing and personalized care planning.")
    return recommendations

