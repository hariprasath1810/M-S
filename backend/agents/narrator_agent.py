from backend.models import Recommendation
from .base_agent import BaseAgent

class NarratorAgent(BaseAgent):
    def run(self, recommendation: Recommendation) -> str:
        prompt = f"""Explain to a merchant why this price or markdown is optimal using business language. Keep the summary under 80 words.

        Recommendation:
        - SKU: {recommendation.sku_id}
        - Store: {recommendation.store_id}
        - Recommended Price: {recommendation.recommended_price}
        - Reason: {recommendation.reasoning}
        - Confidence: {recommendation.confidence}
        """

        response = self.model.generate_content(prompt)
        return response.text
