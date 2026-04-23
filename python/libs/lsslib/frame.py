"""
Defines whether a file name has a frame number in it, and some properties of the number.
"""

import re


class Frame:
    """
    A file name with a frame number in it.
    Regular expression defines defines the structure.
    Can be cast to an int based on the embedded frame number.
    """

    REGEX_PATTERN = r"^(?P<stem>.*?\.)(?P<frame>\d+)(?P<suffix>\.\w+)$"

    @classmethod
    def make_frame(cls, name) -> "Frame | None":
        """Factory: if the frame pattern matches, make a Frame, otherwise return None."""
        match = re.match(cls.REGEX_PATTERN, name)
        if match:
            return Frame(name, match)
        else:
            return None

    def __init__(self, name: str, match: re.Match[str]):
        """Don't call this to make a frame."""
        self.name = name
        self.frame_match = match

    def __int__(self):
        """Cast to an int based on frame number."""
        return int(self.frame_match.group("frame"))

    @property
    def stem(self) -> str:
        """Stem of name."""
        return self.frame_match.group("stem")

    @property
    def suffix(self) -> str:
        """Suffix (ext) of name."""
        return self.frame_match.group("suffix")

    @property
    def frame_width(self) -> int:
        """Width of the frame number before int conversion, used to determine the padding of the frame numbers in a range."""
        return len(self.frame_match.group("frame"))

    @property
    def frame_leading_zeros(self) -> bool:
        """True if leading zeros were in the frame string. Used to determine when padding should be used."""
        frame_str = self.frame_match.group("frame")
        return frame_str.startswith("0") and len(frame_str) > 1

    def __repr__(self):
        """Display original name."""
        return f"Frame({self.name})"

    def __str__(self):
        """Simple human readable form, but made by re-assembling the parts."""
        frame = int(self)
        return f"{self.stem}{frame:0{self.frame_width}d}{self.suffix}"
