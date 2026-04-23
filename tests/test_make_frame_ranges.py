import pytest

TEST_FRAME_RANGES = [
    # Stride 1 pad 4
    (
        # Input frame names
        [
            "foo.0000.exr",
            "foo.0001.exr",
            "foo.0002.exr",
            "foo.0003.exr",
            "foo.0004.exr",
        ], 
        # Output frame ranges: ranges, display
        [
            ([range(0, 5)], "foo.0-4#4.exr"),
        ],
    ),
    # Discontiguous pad 4
    (
        [
            "foo.0001.exr",
            "foo.0002.exr",
            "foo.0003.exr",
            "foo.0005.exr",
            "foo.0006.exr",
            "foo.0007.exr",
        ], 
        [
            ([range(1, 4), range(5, 8)], "foo.1-3,5-7#4.exr"),
        ],
    ),
    # Stride 5 pad 4
    (
        [
            "foo.0000.exr",
            "foo.0005.exr",
            "foo.0010.exr",
            "foo.0015.exr",
        ],
        [
            ([range(0, 16, 5)], "foo.0-15x5#4.exr"),
        ],
    ),
    # Stride 1 pad 4
    # Stride 1 pad 3
    (
        [
            "foo.0001.exr",
            "foo.0002.exr",
            "foo.0003.exr",
            "foo.001.exr",
            "foo.002.exr",
            "foo.003.exr",
        ],
        [
            ([range(1, 4)], "foo.1-3#4.exr"),
            ([range(1, 4)], "foo.1-3#3.exr"),
        ]
    ),
    # Stride 1 pad 0
    (
        [
            "foo.0.exr",
            "foo.1.exr",
            "foo.2.exr",
            "foo.3.exr",
        ],
        ([range(0, 4)], "foo.0-3#.exr")
    ),
]

@pytest.mark.parametrize("names, outputs", TEST_FRAME_RANGES)
def test_make_ranges(names, outputs):
    from lsslib import make_frame_ranges, Frame

    frame_ranges = make_frame_ranges(f for name in names if (f := Frame.make_frame(name)) is not None)

    # NOTE Assumes output order
    for frame_range, (ranges, display) in zip(frame_ranges, outputs):
        # NOTE Assumes ranges are in same order
        for fr_rng, expected_rng in zip(frame_range.ranges, ranges):
            assert fr_rng == expected_rng
        assert str(frame_range) == display
