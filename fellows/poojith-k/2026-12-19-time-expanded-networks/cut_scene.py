"""Make the depot–shelter cut explicit in both native layouts."""

from manim import DashedLine

from scenes import B04CUT as BaseCut


class B04CUT(BaseCut):
    def wrapped(self, phrase, width, size=29, color="#3D3929", bold=False):
        copy = {
            "A, B: depots. N: North. S: South.": "Cut capacity = 2 + 1 + 2 = 5.",
            "Across the cut: 2 + 1 + 2 = 5.": "5 delivered = 5 upper bound.",
        }
        return super().wrapped(copy.get(phrase, phrase), width, size, color, bold)

    def build_visuals(self, portrait, plan_steps=3):
        view = super().build_visuals(portrait, plan_steps)
        labels = {
            text.text: text for text in self.text_objects
            if text.text in {"A0", "B1", "N1", "S2", "s", "t"}
        }
        depot, shelter = labels["B1"].get_center(), labels["N1"].get_center()
        if portrait:
            x = (depot[0] + shelter[0]) / 2
            start = [x, labels["A0"].get_top()[1] + 0.13, 0]
            end = [x, labels["t"].get_bottom()[1], 0]
        else:
            y = (depot[1] + shelter[1]) / 2
            start = [labels["s"].get_left()[0] - 0.18, y, 0]
            end = [labels["t"].get_right()[0] + 0.18, y, 0]
        divider = DashedLine(start, end, color="#6B6350", stroke_width=3.0, dash_length=0.17)
        view.add_to_back(divider)
        return view
