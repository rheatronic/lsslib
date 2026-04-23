"""A module for making FrameRanges, such as those used in the image frame files."""

from collections.abc import Iterable
from .frame import Frame
from .frame_range import FrameRange
from logging import getLogger


logger = getLogger(__name__)

type BinningKey = tuple[str, str, int]


def make_frame_ranges(raw_frames: Iterable[Frame]) -> Iterable[FrameRange]:
    """
    Given an iterable of Frames, make the FrameRanges, of which there may be fewer.
    These are grouped by stem, suffix and whether leading zeros are present.
    """
    logger.debug("Processing frames")
    logger.debug("")

    # Algorithm:
    # 1) Bin by stem, suffix and width, noting whether a bin contains a file with leading zero
    # Now we have two dicts, one from key to list of Frames, another from key to bool "has leading zeros"
    # 2) Any bins without leading zeroes goes pushed into a "zero width" bin (will be unpadded files)
    # Now the Frame dict's width means "pad"
    # 3) In each bin, compress Frames into FrameRanges

    def binning_key(frame: Frame) -> BinningKey:
        return frame.stem, frame.suffix, frame.frame_width

    def zero_bin_key(key: BinningKey) -> BinningKey:
        stem, suffix, width = key
        return stem, suffix, 0

    width_groups: dict[BinningKey, list[Frame]] = {}
    is_group_padded: dict[BinningKey, bool] = {}

    # Bin the frames by binning_key
    for frame in raw_frames:
        key = binning_key(frame)

        # Add the frame to a width group
        width_groups.setdefault(key, []).append(frame)

        if frame.frame_leading_zeros:
            is_group_padded[key] = True

    logger.debug("Frames binned by width:")
    for key, frames in width_groups.items():
        logger.debug(
            f"\t{key} {"padded" if is_group_padded.get(key, False) else "unpadded"}: {frames}"
        )
    logger.debug("")

    pad_groups: dict[BinningKey, list[Frame]] = {}

    # If a bin didn't see any frames with leading zeros,
    # move those frames into a zero "width" bin
    # This changes "width" to mean "padding"
    for key in width_groups.keys():
        if is_group_padded.get(key, False):
            pad_groups[key] = width_groups[key]
        else:
            # Add the frames to the "zero pad" group
            zero_pad_key = zero_bin_key(key)
            pad_groups.setdefault(zero_pad_key, []).extend(width_groups[key])

    logger.debug("Frames binned by padding:")
    for key, frames in pad_groups.items():
        logger.debug(f"\t{key}: {frames}")
    logger.debug("")

    # Compress the Frames into FrameRanges.
    # Ranges can be discontinuous, but must have a consistent stride.
    logger.debug("Compressing frame runs and ranges into FrameRanges")
    logger.debug("")

    for (stem, suffix, padding), frame_group in pad_groups.items():
        logger.debug(
            f"Processing bin for: stem {stem} suffix {suffix} padding {padding}"
        )
        logger.debug("")

        # Frame groups must contain at least one frame
        assert frame_group

        # Convert list of frames into list of frame numbers
        frames = [int(frame) for frame in frame_group]
        frames.sort()

        # Steps between frame numbers in the sequence,
        # e.g. [1, 1, 2, 2, 2] for the sequence [1, 2, 3, 5, 7, 9]
        steps = [int(j) - int(i) for i, j in zip(frames[:-1], frames[1:])]

        # Frame list can't have duplicates. The list is sorted so this would show as a "zero" step.
        assert all(steps)

        # Group sequences of numbers with the same step size, padding into ranges,
        # e.g. [1, 2, 3], [5, 7, 9] for steps [1, 1, 2, 2, 2]

        # Find runs of frames with a consistent stride.
        # Stride is established by the first step value.

        # Run of frame ranges with consistent step
        ranges: list[range] = []

        # Start frame of the current "run" of frames being gathered
        start_frame: None | int = None

        for step_index, current_step in enumerate(steps):
            # A given step index compares frames at the following indices:
            previous_frame_index = step_index
            current_frame_index = step_index + 1

            logger.debug("Run state:")
            logger.debug(f"frames\t{frames}")
            logger.debug(f"steps\t{steps}")
            logger.debug(f"ranges\t{ranges}")
            logger.debug(f"start_frame={start_frame!r}")
            logger.debug(f"step_index={step_index} previous_frame={previous_frame_index} current_frame_index={current_frame_index}")
            logger.debug("")

            if start_frame is None:
                # First frame of a new run of frames
                # We always begin at the second frame of a potential run
                # Don't clear ranges here: multiple runs go into the
                # ranges list.
                start_frame = frames[previous_frame_index]
                logger.debug(f"\tSet start frame for next range, {start_frame}")
            else:
                # Compare current to previous step increment
                previous_step = steps[step_index - 1]
                if current_step != previous_step:
                    # Frame is a step discontinuity, e.g.
                    # 1, 2, 3, 5, 7, 9 frames
                    #    1, 1, 2, 1, 1 step delta
                    #          ^
                    #    0, 1, 2, 3, 4 step index
                    # 0, 1, 2, 3, 4, 5 frame index
                    #    -  Y  N  -  Y assign or compare step
                    # At step/frame indices 2,3
                    # This signals the end of a range in the run.
                    # So we'll make a new range and reset start_frame to gather next.
                    #
                    # If there are no existing ranges, add and continue. First range in a run.
                    # If the step of the last range MATCHES the new range, add and continue. Next range in a run.
                    # If the step of the last range DIFFERS, the new range is a new FrameSequence.

                    # Make a new range

                    # Last frame that matched is the end of the range
                    last_frame = frames[previous_frame_index]

                    # Make a new range for the run of frames up to previous frame
                    new_range = range(
                        start_frame, last_frame + previous_step, previous_step
                    )
                    logger.debug(f"\tnew_range {new_range}")

                    # Reset the start_frame to begin the next range of frames at top of loop
                    # I.e. we are on index -1 of the steps list for the next run
                    start_frame = None
                    logger.debug(f"\tCleared start frame")

                    if not ranges or ranges[-1].step == new_range.step:
                        # Either no previous range, or previous range has same step/stride; add range and continue the run
                        if not ranges:
                            logger.debug(f"\tNo prior ranges, add and continue the run")
                        else:
                            logger.debug(
                                f"\tPrior range has same step: {ranges[-1].step}, and and continue the run"
                            )

                        ranges.append(new_range)

                    else:
                        # New range changes to different step
                        logger.debug(
                            f"\trange has new step: {ranges[-1].step} !={new_range.step}, previous run ends"
                        )

                        # yield the run of frames so far (ranges)
                        logger.debug(
                            f"\tyield FrameRange({stem}, {ranges}, {padding}, {suffix})"
                        )
                        yield FrameRange(stem, ranges, padding, suffix)

                        # next run of ranges begins with our new range
                        ranges = [new_range]
                        logger.debug("\tranges reset to list of new_range")

                else:
                    # Frame is a step continuation
                    logger.debug(
                        f"\tframe {frames[current_frame_index]} continues the run"
                    )

            logger.debug("")

        # If there's an open start frame, make a range for it.
        if start_frame:
            logger.debug("Open start frame at end, making final range.")
            last_frame = frames[-1]

            last_range_start = start_frame
            last_range_step = steps[-1]
            last_range_stop = last_frame + last_range_step

            r = range(last_range_start, last_range_stop, last_range_step)
            logger.debug(f"\tFinal range {r}")
            ranges.append(r)

        # If there are remaining ranges, make a FrameRange for them.
        if ranges:
            logger.debug("Remaining ranges, yielding final FrameRange")
            logger.debug(f"\tFinal FrameRange({stem}, {ranges}, {padding}, {suffix})")
            yield FrameRange(stem, ranges, padding, suffix)

    logger.debug("done")
    logger.debug("")
