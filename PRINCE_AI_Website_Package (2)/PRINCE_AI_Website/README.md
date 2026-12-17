# PRINCE AI Website

A starter Flask website with a chat interface and a simple photo editor.

## Run locally on Windows

1. Install Python 3.11 or newer.
2. Open Command Prompt in this folder.
3. Run:
   ```bash
   py -m pip install -r requirements.txt
   py app.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.

## Connect local Ollama

Keep Ollama running with the `qwen2.5:1.5b` model. By default, the app calls
`http://127.0.0.1:11434`. This works when Flask and Ollama run on the same PC.

## Hosting note

A hosted website cannot normally reach Ollama running on your own PC through
127.0.0.1. A separate AI server or secure authenticated tunnel is needed.
Do not expose Ollama's port directly to the public internet.

This package is a starter project, not a deployed/live website. Free hosting
providers may sleep, limit memory, or change their free plans. Check current
terms before deploying. Do not add payment details if you do not want paid use.
