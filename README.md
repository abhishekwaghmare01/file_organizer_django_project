# File Organizer - Django Web Application

A beginner-friendly File Organizer made with Python, Django, HTML and CSS.

## What it does
- Accepts a folder path from the user.
- Scans files directly inside that folder.
- Sorts files into Images, Documents, Videos, Music, Code and Others.
- Handles duplicate names by adding `_1`, `_2`, etc.
- Skips hidden files and subfolders.
- Supports Preview (dry-run) before moving files.
- Saves activity in `organizer.log`.
- Displays a result summary on the website.

## Setup on Windows

1. Extract the ZIP file.
2. Open the `file_organizer_django` folder in VS Code.
3. Open the terminal in this folder.
4. Install Django:

   `python -m pip install -r requirements.txt`

5. Create database tables:

   `python manage.py migrate`

6. Start the server:

   `python manage.py runserver`

7. Open this address in your browser:

   `http://127.0.0.1:8000/`

## How to use

1. Create or choose a folder that contains mixed files.
2. Copy its full path, for example `C:\\Users\\YourName\\Downloads\\OrganizerTest`.
3. Paste the folder path into the website.
4. Click **Preview Files** first. This does not move files.
5. Check the preview list and summary.
6. Click **Organize Files** to move the files into category folders.

The sample folder included with this project is `sample_files`. You can use its full path to test the project.

## Categories

| Category | Common extensions |
|---|---|
| Images | jpg, jpeg, png, gif, bmp, webp, svg |
| Documents | pdf, doc, docx, txt, xls, xlsx, ppt, pptx, csv |
| Videos | mp4, mkv, mov, avi, webm |
| Music | mp3, wav, aac, flac, ogg, m4a |
| Code | py, java, js, html, css, cpp, sql, json, xml |
| Others | Extensions not listed above |

To add extensions, open `organizer/services.py` and update the `CATEGORIES` dictionary.

## Important
- This app moves files on the computer where Django is running. It does not organize a visitor's remote computer.
- Only files directly inside the selected folder are processed.
- Hidden files and subfolders are skipped.
- Always use Preview first and keep a backup of important files.
- Do not run this project as a public website. It is designed for local learning and testing.
