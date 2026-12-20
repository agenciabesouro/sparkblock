# test_sparkblock.py
"""
Tests for sparkblock module.
"""

import unittest
from sparkblock import sparkblock

class Testsparkblock(unittest.TestCase):
    """Test cases for sparkblock class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = sparkblock()
        self.assertIsInstance(instance, sparkblock)
        
    def test_run_method(self):
        """Test the run method."""
        instance = sparkblock()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
