# lss library and command

Studios produce a ton of data. And a lot of that data is sequential in nature - image
sequences, animated geometry caches, etc etc. Inspecting the contents of directories that host
sequential data can be a bit mind numbing without additional tooling. One might want to confirm
that a sequence of data is contiguous, identify first and last frames, confirm stride lengths etc.
None of this is simple without some help.

## Library liblss

The library `lsslib` groups files into sequences, and is used in a cli tool `lss`, to display
file sequences in a compact representation.

## Command lss

The `lss` command operates on the current working directory if called
without an explicit path. Otherwise, it takes a path as input. Other than representing
sequences in a compact form, it behaves more or less like `ls -1`

## Build, Test and Install

Made with the [Academy Software Foundation's rez system](https://rez.readthedocs.io/en/stable/installation.html). Check link for installation instructions.

Supports rez build, test and install. Build can optionally generate documentation.

Used as a `rez-env` requirment, provides the lss command (tool in rez parlance).
