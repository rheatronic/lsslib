name = "lss"

version = "0.1.0"

description = "A library for representing numbered seqeunces of file names, and a corresponding shell command."

authors = ["rhea.a.fischer@gmail.com"]

requires = [
    "python>=3.12",
]

tools = ["lss"]

build_command = "python3 ../rezbuild.py {root} {install_path} {install}"

tests = {
    "all": {
        "command": "python3 -m pytest -x --cov={root}/python {root}/tests -o log_cli=true -o log_cli_level=INFO",
        "requires": ["pytest-9", "pytest_cov-7"],
    },
}

def commands():
    alias("lss", "python3 {root}/python/tools/lss.py") # type: ignore
    env.PYTHONPATH.append("{root}/python/libs") # type: ignore
