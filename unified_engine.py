
from satellite_engine import AETHERSatelliteEngine
from vegetation_engine import AETHERVegetationEngine
from water_engine import AETHERWaterEngine
from change_detection_engine import AETHERChangeDetection
from risk_assessment_engine import AETHEREnvironmentalRiskEngine
from ai_engine import AETHERPredictionEngine
from alert_engine import AETHERAlertEngine


class AETHERUnifiedEngine:

    def __init__(self):
        self.satellite = AETHERSatelliteEngine()
        self.vegetation = AETHERVegetationEngine()
        self.water = AETHERWaterEngine()
        self.change = AETHERChangeDetection()
        self.risk = AETHEREnvironmentalRiskEngine()
        self.ai = AETHERPredictionEngine()
        self.alerts = AETHERAlertEngine()

        self.results = {}

    def analyze(
        self,
        image_path,
        before_path=None,
        after_path=None,
        red_band=3,
        green_band=2,
        nir_band=4
    ):

        print("\n" + "=" * 55)
        print("AETHER UNIFIED ENVIRONMENTAL INTELLIGENCE")
        print("=" * 55)

        # 1. Satellite Analysis
        image_info = self.satellite.load_image(image_path)

        ndvi = self.satellite.calculate_ndvi(
            red_band=red_band,
            nir_band=nir_band
        )

        satellite_stats = self.satellite.get_statistics()
        image = self.satellite.image

        if not 1 <= red_band <= image.shape[0]:
            raise ValueError("Invalid red band number.")

        if not 1 <= nir_band <= image.shape[0]:
            raise ValueError("Invalid NIR band number.")

        if not 1 <= green_band <= image.shape[0]:
            raise ValueError("Invalid green band number.")

        # 2. Vegetation Intelligence
        self.vegetation.calculate_ndvi(
            image[red_band - 1],
            image[nir_band - 1]
        )

        self.vegetation.detect_vegetation()
        vegetation_stats = self.vegetation.get_statistics()

        # 3. Water Intelligence
        self.water.calculate_ndwi(
            image[green_band - 1],
            image[nir_band - 1]
        )

        self.water.detect_water()
        water_stats = self.water.get_statistics()

        # 4. Change Detection and Risk Assessment
        change_results = None
        risk_results = None
        alert_results = None

        if before_path and after_path:

            change_results = self.change.analyze(
                before_path,
                after_path,
                red_band=red_band,
                nir_band=nir_band
            )

            change_stats = change_results["statistics"]

            risk_results = self.risk.assess({
                "Mean NDVI After":
                    change_stats["Mean NDVI After"],

                "Mean NDVI Change":
                    change_stats["Mean NDVI Change"],

                "Vegetation Decreased (%)":
                    change_stats["Vegetation Decreased (%)"]
            })

            # 5. Alert Generation
            alert_results = self.alerts.evaluate_risk(
                risk_results["Environmental Risk Score"]
            )

        # 6. AI Status
        ai_status = self.ai.get_status()

        # 7. Unified Results
        self.results = {
            "platform": "AETHER",

            "image_information": image_info,

            "satellite_intelligence": {
                "statistics": satellite_stats,
                "ndvi_map": ndvi,
                "figure": self.satellite.plot_ndvi()
            },

            "vegetation_intelligence": {
                "statistics": vegetation_stats,
                "figure": self.vegetation.plot_vegetation_map()
            },

            "water_intelligence": {
                "statistics": water_stats,
                "figure": self.water.plot_water_map()
            },

            "change_detection": change_results,
            "risk_assessment": risk_results,
            "alert": alert_results,
            "alert_status": self.alerts.get_status(),
            "ai_status": ai_status
        }

        print("\nSATELLITE ANALYSIS: COMPLETED")
        print("VEGETATION ANALYSIS: COMPLETED")
        print("WATER ANALYSIS: COMPLETED")

        if change_results:
            print("CHANGE DETECTION: COMPLETED")
            print("RISK ASSESSMENT: COMPLETED")
            print("ALERT GENERATION: COMPLETED")
        else:
            print("CHANGE DETECTION: WAITING FOR TWO IMAGES")
            print("RISK ASSESSMENT: WAITING FOR CHANGE DATA")
            print("ALERT GENERATION: WAITING FOR RISK DATA")

        print("AI MODEL STATUS:", ai_status)
        print("ALERT ENGINE STATUS:", self.alerts.get_status())

        print("\nAETHER UNIFIED ANALYSIS COMPLETED")

        return self.results

    def get_results(self):
        return self.results

    def get_summary(self):

        if not self.results:
            return {"Status": "No analysis available"}

        summary = {
            "Platform": "AETHER",

            "Satellite": self.results[
                "satellite_intelligence"
            ]["statistics"],

            "Vegetation": self.results[
                "vegetation_intelligence"
            ]["statistics"],

            "Water": self.results[
                "water_intelligence"
            ]["statistics"],

            "AI Model": self.results["ai_status"],

            "Alert Engine": self.results["alert_status"]
        }

        if self.results["change_detection"]:
            summary["Change Detection"] = (
                self.results["change_detection"]["statistics"]
            )

        if self.results["risk_assessment"]:
            summary["Risk Assessment"] = (
                self.results["risk_assessment"]
            )

        if self.results["alert"]:
            summary["Alert"] = self.results["alert"]

        return summary
