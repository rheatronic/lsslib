import pytest


# Frame paths with 4 padded frame numbers
VALID_FRAME_PATHS = [
    # Valid frame paths with 4 padded frame numbers
    ("foo.0001.exr", "foo.", 1, 4, True, ".exr"),
    ("foo.0005.exr", "foo.", 5, 4, True, ".exr"),
    ("foo.0010.exr", "foo.", 10, 4, True, ".exr"),
    # Valid frame paths with 3 padded frame numbers
    ("foo.001.exr", "foo.", 1, 3, True, ".exr"),
    ("foo.005.exr", "foo.", 5, 3, True, ".exr"),
    ("foo.010.exr", "foo.", 10, 3, True, ".exr"),
    # Valid frame paths with no padded frame numbers
    ("foo.1.exr", "foo.", 1, 1, False, ".exr"),
    ("foo.5.exr", "foo.", 5, 1, False, ".exr"),
    ("foo.10.exr", "foo.", 10, 2, False, ".exr"),
]

NON_FRAME_PATHS = [
    "foo.exr",
    "foo.bar.exr",
    "foo.0001",
    "foo.0001-0005",
    "foo.0001-0010x2",
    "foo.0001-0010x2,0012",
    "foo.0001-0010x2,0012-0015",
    "foo.-0001.exr",
]


@pytest.mark.parametrize(
    "path, expected_stem, expected_frame_number, frame_width, leading_zeros, expected_suffix",
    VALID_FRAME_PATHS,
)
def test_valid_frame_paths(
    path, expected_stem, expected_frame_number, frame_width, leading_zeros, expected_suffix
):
    from lsslib import Frame

    f = Frame.make_frame(path)
    assert f

    assert f.stem == expected_stem
    assert int(f) == expected_frame_number
    assert f.frame_width == frame_width
    assert f.frame_leading_zeros == leading_zeros
    assert f.suffix == expected_suffix
    assert str(f) == path


@pytest.mark.parametrize("path", NON_FRAME_PATHS)
def test_non_frame_paths(path):
    from lsslib import Frame

    f = Frame.make_frame(path)
    assert not f
