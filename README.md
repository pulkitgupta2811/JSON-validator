# JSON Validator Script

## 1. Project Title & Goal
This project validates user profile data from a JSON file by checking email format and age correctness.

## 2. Setup Instructions
1. Ensure Python is installed.
2. Place `users.json` in the project folder.
3. Run the script using:
   python main.py

## 3. The Logic (How I Thought)
I used Python’s built-in JSON module to load and iterate through user data.

The validation rules were implemented using simple condition checks to ensure clarity and maintainability.

The main challenge was handling multiple validation errors for a single user, which I solved by collecting errors in a list and printing them together.

## 4. Output Screenshots
Below is the screenshot showing the validation results printed in the console.

![Output Screenshot](screenshots/output.png)

## 5. Future Improvements
With more time, I would add regex-based email validation and export validation results to a report file.
