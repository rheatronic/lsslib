import pytest

TEST_DISPLAYS = [
    ("stem.", [range(1, 11)], 0, ".exr", "stem.1-10#.exr"),
    ("stem.", [range(1, 11)], 4, ".exr", "stem.1-10#4.exr"),
    ("stem.", [range(1, 11), range(20, 31)], 4, ".exr", "stem.1-10,20-30#4.exr"),
    ("stem.", [range(5, 16)], 5, ".exr", "stem.5-15#5.exr"),
    ("stem.", [range(1000, 1016)], 4, ".exr", "stem.1000-1015#4.exr"),
    ("stem.", [range(1, 2)], 4, ".exr", "stem.1#4.exr"),
]

TEST_INVALID = [
    ("stem.", [range(1,10, 2), range(5, 10, 3)], 0, ".exr")
]

@pytest.mark.parametrize("stem, ranges, padding, suffix", TEST_INVALID)
def test_invalid_frame_ranges(stem, ranges, padding, suffix):
    from lsslib import FrameRange
    with pytest.raises(ValueError):
        FrameRange(stem, ranges, padding, suffix)

@pytest.mark.parametrize("stem, ranges, padding, suffix, display", TEST_DISPLAYS)
def test_frame_range_formatting(stem, ranges, padding, suffix, display):
    from lsslib import FrameRange
    fr = FrameRange(stem, ranges, padding, suffix)
    assert str(fr) == display
