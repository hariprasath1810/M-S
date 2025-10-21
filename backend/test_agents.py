import unittest
from unittest.mock import patch, MagicMock
from backend.agents.narrator_agent import NarratorAgent
from backend.models import Recommendation
import os

class TestNarratorAgent(unittest.TestCase):
    @patch('google.generativeai.GenerativeModel')
    def test_run(self, MockGenerativeModel):
        # Set a dummy API key for the test environment
        os.environ["GEMINI_API_KEY"] = "test_key"

        # Mock the Gemini API response
        mock_response = MagicMock()
        mock_response.text = "This is a test explanation."
        MockGenerativeModel.return_value.generate_content.return_value = mock_response

        # Create a recommendation object
        recommendation = Recommendation(
            sku_id="123",
            store_id="abc",
            recommended_price=10.99,
            reasoning="Test reasoning",
            confidence=0.9,
        )

        # Run the agent
        agent = NarratorAgent()
        result = agent.run(recommendation)

        # Assert the result
        self.assertEqual(result, "This is a test explanation.")
