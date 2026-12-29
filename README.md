# Clinical Trial Document Assistant

Searches made-up study protocols and shows the exact text with its source.
All documents are fictional, for testing only.

## Run
- `python ask.py` - ask a question
- `python run_tests.py` - test the search
- `python check_window.py` - test the visit window checker

## Current results
- Search: 10 of 10 test questions pick the correct source (keyword search).
- Visit windows: 6 of 6 checks correct, including the first and last allowed days.

## Design choice
Visit dates are calculated with plain Python, not by an AI model.
The same question always gives the same answer, shown with the protocol rule and source.