# COR Typing Speed Test App

A simple desktop typing test built with Python and Tkinter.

The app gives you a short passage to type, starts the clock when you press your first key, and shows your typing speed and accuracy after 60 seconds.

## What it does

- Runs a 60-second typing test
- Selects a practice passage at random for each new round
- Starts the countdown when you begin typing
- Calculates words per minute (WPM)
- Calculates character accuracy against the displayed text
- Shows the result in the app and in a pop-up window
- Lets you reset and start another test

## Getting started

This project uses Python’s built-in Tkinter library, so no additional packages are required.

```bash
git clone https://github.com/okwuchukwuchiedozie-stack/COR-Assessing-Typing-Speed-App.git
cd COR-Assessing-Typing-Speed-App
python main.py
```

On Windows, use this command if `python` is not recognised:

```bash
py main.py
```

## How to use it

1. Run `main.py`.
2. Read the passage displayed in the app.
3. Click into the input field and begin typing.
4. The 60-second timer begins with your first key press.
5. When time is up, the app displays your WPM and accuracy.
6. Click **Start/Reset** whenever you want a new passage and a fresh test.

## Results

The app reports:

- **WPM** — based on the number of words typed during the 60-second test
- **Accuracy** — the percentage of typed characters that match the passage in the correct position
- **Time** — the total test duration

## Project structure

```text
COR-Assessing-Typing-Speed-App/
├── main.py       # Tkinter interface, timer, and scoring logic
└── README.md
```

## Built with

- [Python](https://www.python.org/)
- [Tkinter](https://docs.python.org/3/library/tkinter.html)

## Possible improvements

Some useful ideas for a future version:

- Add different test lengths, such as 30 or 120 seconds
- Highlight incorrect characters while the user is typing
- Save previous scores and show progress over time
- Add a high-score table
- Let users choose a typing topic or difficulty level
