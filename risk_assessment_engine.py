import math


class AETHEREnvironmentalRiskEngine:

    def __init__(self):
        self.results = {}

    @staticmethod
    def clamp(value, minimum=0, maximum=100):
        return max(minimum, min(maximum, value))

    def assess(self, statistics):

        required = [
            "Mean NDVI After",
            "Mean NDVI Change",
            "Vegetation Decreased (%)"
        ]

        for key in required:
            if key not in statistics:
                raise ValueError(f"Missing input: {key}")

            if not math.isfinite(float(statistics[key])):
                raise ValueError(f"Invalid input: {key}")

        ndvi_after = float(statistics["Mean NDVI After"])
        ndvi_change = float(statistics["Mean NDVI Change"])
        vegetation_decreased = float(
            statistics["Vegetation Decreased (%)"]
        )

        if not -1 <= ndvi_after <= 1:
            raise ValueError("NDVI must be between -1 and 1.")

        if not -2 <= ndvi_change <= 2:
            raise ValueError("Invalid NDVI change value.")

        if not 0 <= vegetation_decreased <= 100:
            raise ValueError("Percentage must be between 0 and 100.")

        # Component 1: Vegetation decline
        decline_score = self.clamp(vegetation_decreased)

        # Component 2: Negative NDVI change
        change_score = self.clamp(
            max(0, -ndvi_change) / 0.5 * 100
        )

        # Component 3: Current vegetation stress indicator
        stress_score = self.clamp(
            (0.5 - ndvi_after) / 1.0 * 100
        )

        # Combined environmental screening score
        risk_score = (
            decline_score * 0.45 +
            change_score * 0.35 +
            stress_score * 0.20
        )

        risk_score = round(risk_score, 2)

        if risk_score < 25:
            risk_level = "LOW"
        elif risk_score < 50:
            risk_level = "MODERATE"
        elif risk_score < 75:
            risk_level = "HIGH"
        else:
            risk_level = "CRITICAL"

        recommendations = []

        if vegetation_decreased >= 20:
            recommendations.append(
                "Investigate areas showing vegetation decline."
            )

        if ndvi_change < -0.10:
            recommendations.append(
                "Monitor significant negative vegetation changes."
            )

        if ndvi_after < 0.20:
            recommendations.append(
                "Conduct further assessment of vegetation stress."
            )

        if not recommendations:
            recommendations.append(
                "Continue periodic satellite monitoring."
            )

        reasons = []

        if decline_score >= 25:
            reasons.append("Vegetation decline detected.")

        if change_score >= 20:
            reasons.append("Negative NDVI change detected.")

        if stress_score >= 30:
            reasons.append("Low vegetation index observed.")

        if not reasons:
            reasons.append(
                "No major vegetation stress indicators detected "
                "by the current screening model."
            )

        self.results = {
            "Environmental Risk Score": risk_score,
            "Risk Level": risk_level,
            "Vegetation Decline Score": round(decline_score, 2),
            "NDVI Change Score": round(change_score, 2),
            "Vegetation Stress Score": round(stress_score, 2),
            "Risk Factors": reasons,
            "Recommendations": recommendations,
            "Model Type": "Rule-Based Environmental Screening"
        }

        return self.results
