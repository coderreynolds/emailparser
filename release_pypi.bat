@echo off
REM ===== Release to real PyPI =====
REM bump patch version automatically
bump-my-version bump patch

REM clean old builds
rmdir /s /q dist 2>nul
rmdir /s /q build 2>nul
del /q *.egg-info 2>nul

REM rebuild package
py -m build

REM upload to PyPI
py -m twine upload dist/*

echo Release uploaded to PyPI successfully!
