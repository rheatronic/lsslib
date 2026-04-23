"""
Representation of a range of Frames.
"""

from collections.abc import Iterable


class FrameRange:
    """
    A class representing a range of Frames which share a consistent prefix, extension and padding.
    The frame numbers are represented by a list of ranges, which must all have same step.
    Principally, it defines a display format. See __str__.

    The FrameRange factory is make_frame_ranges. 
    """

    def __init__(
        self,
        stem: str,
        ranges: Iterable[range],
        padding: int,
        suffix: str,
    ):
        """
        A FrameRange is one or more ranges of frame numbers with consistent:
        
        - stem
        - padding
        - step across ranges
        - suffix
        """

        # Consistency checks
        it = iter(ranges)
        first = next(it, None)
        if first is None:
            raise ValueError("FrameRange requires at least one range")
        if not all(r.step == first.step for r in it):
            raise ValueError("FrameRange ranges must all have same step")
        if first.step < 1:
            raise ValueError("FrameRange step must be >0")
        else:
            step = first.step

        self.stem = stem
        self.ranges = ranges
        self.step = step
        self.padding = padding
        self.suffix = suffix

    def __repr__(self):
        return f"FrameRange(stem='{self.stem}', suffix='{self.suffix}', padding={self.padding}, range={self.ranges})"

    def __str__(self):
        """
        Human readable string representation for a FrameRange.
        Stride is only displayed if not one,
        and padding is only displayed if not zero.

        E.g.:

        - Stride one without padding: frame.5-6,8,11-13 -> 5,6,8,11,12,13
        - Stride 2 without padding: frame.5-9,13,17-21x2 -> 5,7,9,13,17,19,21
        - Stride one with pad 4: frame.5-6,8,11-13#4 -> 0005,0006,0008,0011,0012,0013
        - Stride 2 with pad 4: frame.5-9,13,17-21x2#4 -> 0005,0007,0009,0013,0017,0019,0021
        """

        def format_one_range(rng: range) -> str:
            if len(rng) > 1:
                return f"{rng.start}-{rng[-1]}"
            else:
                return f"{rng.start}"

        frame_ranges_str = ",".join(format_one_range(r) for r in self.ranges)

        if self.step > 1:
            frame_ranges_str += f"x{self.step}"

        if self.padding > 0:
            frame_ranges_str += f"#{self.padding}"
        else:
            frame_ranges_str += f"#"

        return f"{self.stem}{frame_ranges_str}{self.suffix}"
