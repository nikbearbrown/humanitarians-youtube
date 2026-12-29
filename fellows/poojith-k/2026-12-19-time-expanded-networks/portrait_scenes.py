"""Portrait caption sized for the native layout."""

from scenes import B01LAYERS as BaseLayers


class B01LAYERS(BaseLayers):
    def wrapped(self, phrase, width, size, color, bold=False):
        if phrase == "Wait arrows keep units in place.":
            size = 30
        return super().wrapped(phrase, width, size, color, bold)
