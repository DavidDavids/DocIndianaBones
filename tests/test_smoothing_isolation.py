
import unittest
from unittest.mock import MagicMock, patch
import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent.parent))

from src.archivist import Archivist
from src.models import Block
from src.config import OllamaConfig

class TestSmoothingPass(unittest.TestCase):
    def setUp(self):
        self.mock_ollama_config = MagicMock(spec=OllamaConfig)
        self.mock_ollama_client = MagicMock()
        # Mock generate to return a bridge string (as confirmed by code inspection, generate returns str)
        self.mock_ollama_client.generate.return_value = "This is a smooth transition sentence."

        self.archivist = Archivist(
            input_dir=Path("dummy_in"),
            output_dir=Path("dummy_out"),
            ollama_config=self.mock_ollama_config
        )
        # Inject mock client
        self.archivist.ollama = self.mock_ollama_client

    def test_apply_smoothing_pass(self):
        # Create 2 dummy blocks
        block1 = Block(
            block_id="b1", source_file="src.md", content="Block 1 content end.",
            subsystem="test", category="unit", doc_type="vision"
        )
        block2 = Block(
            block_id="b2", source_file="src.md", content="Block 2 content start.",
            subsystem="test", category="unit", doc_type="vision"
        )
        
        blocks = [block1, block2]
        
        # Run smoothing
        print("\nTesting _apply_smoothing_pass...")
        smoothed = self.archivist._apply_smoothing_pass(blocks, "vision")
        
        # Verify structure
        self.assertEqual(len(smoothed), 3, "Should have 3 blocks (A, Bridge, B)")
        
        # Check Block 1
        self.assertEqual(smoothed[0].block_id, "b1")
        
        # Check Bridge
        bridge = smoothed[1]
        self.assertEqual(bridge.doc_type, "bridge")
        self.assertEqual(bridge.source_file, "ai_bridge")
        self.assertIn("<!-- bridge -->", bridge.content)
        self.assertIn("This is a smooth transition sentence.", bridge.content)
        
        # Check Block 2
        self.assertEqual(smoothed[2].block_id, "b2")
        
        print("Success! Smoothing pass logic verified.")

if __name__ == '__main__':
    unittest.main()
