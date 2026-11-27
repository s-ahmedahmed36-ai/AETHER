class AETHERAlertEngine:

    def __init__(self):
        self.alert_history = []

    def evaluate_risk(self, risk_score):

        risk_score = float(risk_score)

        if not 0 <= risk_score <= 100:
            raise ValueError(
                "Risk score must be between 0 and 100."
            )

        if risk_score >= 75:
            level = "CRITICAL"
            message = "Critical environmental risk detected."

        elif risk_score >= 50:
            level = "HIGH"
            message = "High environmental risk detected."

        elif risk_score >= 25:
            level = "MODERATE"
            message = "Moderate environmental risk detected."

        else:
            level = "LOW"
            message = "Low environmental risk detected."

        alert = {
            "risk_score": risk_score,
            "level": level,
            "message": message
        }

        self.alert_history.append(alert)

        return alert

    def get_alert_history(self):
        return self.alert_history

    def get_status(self):
        return {
            "engine": "AETHER Alert Engine",
            "total_alerts": len(self.alert_history),
            "status": "ACTIVE"
        }