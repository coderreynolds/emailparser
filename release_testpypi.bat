@echo off
REM ===== Release to TestPyPI =====
REM bump patch version automatically
bump-my-version bump patch

REM clean old builds
rmdir /s /q dist 2>nul
rmdir /s /q build 2>nul
del /q *.egg-info 2>nul

REM rebuild package
py -m build

REM upload to TestPyPI
py -m twine upload --repository testpypi dist/*
