
import unittest

from src.engine import LineageGraph
from src.models import Edge


class LineageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.graph = LineageGraph(
            [
                Edge("raw", "stg"),
                Edge("stg", "fact"),
                Edge("fact", "mart"),
                Edge("dim", "mart"),
            ]
        )

    def test_downstream_traversal(self) -> None:
        self.assertEqual(self.graph.downstream("raw"), ["fact", "mart", "stg"])

    def test_upstream_traversal(self) -> None:
        self.assertEqual(self.graph.upstream("mart"), ["dim", "fact", "raw", "stg"])


if __name__ == "__main__":
    unittest.main()
