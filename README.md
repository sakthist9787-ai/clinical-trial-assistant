# Clinical Trial Document Assistant

Searches made-up study protocols and shows the exact text with its source.
All documents are fictional, for testing only.

## Run
- `pip install -r requirements.txt`
- `python assistant.py` - ask a question
- `python test_assistant.py` - show results for the 10 test questions
- `python search_meaning.py` - compare keyword and meaning search
- `python check_window.py` - test the visit window checker

## Results
- Reworded questions: keyword search found 0 of 5, meaning search found 5 of 5.
- 10 test questions: all 7 answerable ones got the right section or calculation.
- None of the 3 questions without an answer was marked FOUND.
- Visit windows: 6 of 6 checks correct.

## Design choices
- Visit dates are calculated with plain Python, not by an AI model.
- Answers are marked FOUND, PLEASE CHECK or NOT FOUND based on the match score.
- One cutoff was not enough: a question with no answer scored 0.32, while a correct match scored 0.29. Scores from 0.20 to 0.34 go to a person to check.

## Limits
Three short fictional protocols and a small test set. The cutoffs need testing on more questions.