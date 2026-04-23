import pytest

def test_main(data_dir):
    from lss import main

    main(("lss", str(data_dir / "contiguous")))

def test_process(data_dir):
    from lss import process

    names = process((data_dir / "contiguous").iterdir())
    assert names == ['abc.exr', 'test.1-3#4.exr', 'test.exr']
