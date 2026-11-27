
from satellite_engine import AETHERSatelliteEngine
from ai_engine import AETHERPredictionEngine


class AETHERIntegrationEngine:

    def __init__(self):
        self.satellite = AETHERSatelliteEngine()
        self.ai = AETHERPredictionEngine()
        self.results = {}

    def analyze(
        self,
        image_path,
        ndwi,
        temperature,
        rainfall,
        red_band=3,
        nir_band=4
    ):

        image_info = self.satellite.load_image(image_path)

        ndvi_map = self.satellite.calculate_ndvi(
            red_band=red_band,
            nir_band=nir_band
        )

        statistics = self.satellite.get_statistics()

        prediction, confidence = self.ai.predict(
            ndvi=statistics["Mean NDVI"],
            ndwi=float(ndwi),
            temperature=float(temperature),
            rainfall=float(rainfall)
        )

        figure = self.satellite.plot_ndvi()

        self.results = {
            "image_information": image_info,
            "satellite_statistics": statistics,
            "environmental_prediction": prediction,
            "prediction_confidence": confidence,
            "ndvi_map": ndvi_map,
            "ndvi_figure": figure
        }

        return self.results

    def get_results(self):
        return self.results

    def get_prediction_summary(self):

        if not self.results:
            return "No analysis available."

        stats = self.results["satellite_statistics"]

        return {
            "Prediction": self.results["environmental_prediction"],
            "Confidence": round(
                self.results["prediction_confidence"], 2
            ),
            "Mean NDVI": round(stats["Mean NDVI"], 4),
            "Vegetation Coverage": round(
                stats["Vegetation Pixels (%)"], 2
            )
        }
