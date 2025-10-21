from backend.models import Recommendation

class NarratorAgent:
    def run(self, recommendation: Recommendation) -> str:
        # Placeholder logic for generating explanations
        return f"The price for {recommendation.sku_id} has been adjusted to {recommendation.recommended_price}."
