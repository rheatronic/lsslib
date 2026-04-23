# Build, Install and Test

This package requires python 3.12 or higher.

Since this is a rez package, please ensure rez is installed and configured ([see this link](https://rez.readthedocs.io/en/stable/installation.html)).

Don't forget to [`rez bind python`](https://rez.readthedocs.io/en/stable/commands/rez-bind.html#rez-bind) *in an admin powershell* to establish intrinsics.

## Build

On Windows, to allow current user to execute scripts in PowerShell:

```
Set-ExecutionPolicy -ExecutionPolicy ByPass -Scope CurrentUser
```

Connect to the project directory and build:

```
rez-build -i
```

This installs the built package in the user's *local* rez package directory.
The `rez-release` command would make it available to everyone if the rez system is configured to do so.

Open a shell that has the command "tool" in the environment with `rez-env`:

```
rez-env lss
```

In the rez managed shell env, run the cmd:

```
lss <directory>
```

## Tests

The tests require the `pytest` and `pycoverage` rez packages get them:

```
rez-pip -i pytest
rez-pip -i pyconverage
```

Again, these will be installed to the user's local rez package directory.

After having built the package, run the tests:

```
rez-test lss
```
