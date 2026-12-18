# secret-scanner: design
 
## Problem
Developers sometimes leave passwords or API keys in their code by mistake and push them to GitHub. Anyone who can see the repo can read them, and deleting the line later does not remove it from the Git history.
 
## Solution
A command-line tool that goes through every file in a folder, line by line, and reports the lines that seem to contain a secret. GitHub Actions will run it on every pull request and block the PR if it finds one.
 
## What counts as a secret
A line is suspicious when a **sensitive name** (such as `password` or `api_key`) is assigned a **non-empty value written directly in quotes**.

**Known false alarms:** the scanner looks for sensitive words anywhere in the name, so it also reports harmless lines like `token_number = '5'`. We accept this for now, because a false alarm costs a few seconds, but a missed password can cost a lot.


 
| Line | Result | Why |
|---|---|---|
| `password = "hunter2"` | report | the real value is in the code |
| `password = input("Password: ")` | ignore | the value comes from the user |
| `password = ""` | ignore | empty, nothing to leak |
| `# remember to change the password` | ignore | talks about a password, contains no value |
 
## Example
`app.py`:
 
```python
user = "mahsa"
password = "hunter2"
```
 
Output:
 
```
app.py, line 2: value assigned to "password"
1 secret found
```
 
The report never prints the secret itself.
 
## Pieces
| Piece | Job |
|---|---|
| `Finding` | stores the file, line number and reason |
| `scan_line(line)` | one line -> a reason, or `None` |
| `scan_file(path)` | one file -> list of findings |
| `scan_folder(path)` | all files in a folder -> list of findings |
| `main` | prints the report |
 
## What can go wrong
- **The folder does not exist:** stop with a clear error message.
- **A file cannot be read as text** (an image, for example): skip it, say so, and continue.
 
## Non-goals
- Finding encrypted or hidden secrets
- Searching the Git history
 
## Later
- Scan files in parallel
- Different kinds of detectors (passwords, API keys, private keys)
- Smarter names: ignore token_number, token_count
 explain 