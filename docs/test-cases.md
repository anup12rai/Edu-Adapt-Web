# Test cases

## Automated
Run `python -m unittest discover -v` from the project root. Tests cover request validation, password handling, planning limits, risk rules, PDF structure and simulation.

## Manual with XAMPP
1. Register and log in. Confirm that a second account has separate records.
2. Import semester 4 twice. Confirm that course codes are not duplicated.
3. Generate a batch. Confirm that generation is disabled until all tasks are complete.
4. Complete the batch and generate more work. Check the calendar and analytics.
5. Download both PDF periods and print or open the files.
6. Record practice grades and run a simulation with different targets.
7. Edit the profile, save a reflection, log out and delete a test account.
