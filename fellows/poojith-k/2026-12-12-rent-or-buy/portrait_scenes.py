"""Keep the two comparison points separate from the portrait rule line."""

from manim import Dot
from scenes import B04OPTIMAL as BaseComparison


class B04OPTIMAL(BaseComparison):
    def setup_chart(self):
        super().setup_chart()
        self.rule_path["line_graph"].set_stroke(width=5)

    def marker(self, x, y, color):
        return Dot(self.axes.c2p(x, y), color=color, radius=0.034)
