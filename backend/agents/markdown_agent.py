from backend.models import MarkdownRecommendation

class MarkdownAgent:
    def run(self, sku_id: str, store_id: str) -> MarkdownRecommendation:
        # Placeholder logic for markdown recommendations
        return MarkdownRecommendation(
            sku_id=sku_id,
            store_id=store_id,
            markdown_percentage=25.0,
            reasoning="To clear out seasonal inventory.",
            confidence=0.85,
        )
