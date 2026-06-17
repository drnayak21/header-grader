# header-grader

A CLI tool to analyze HTTP security headers of any website and grade its security posture.

## Features
- Checks for 6 critical security headers
- Grades the site from A+ to F
- Works on any URL

## Installation
```bash
pip install requests
```

## Usage
```bash
python main.py -u google.com
python main.py -u facebook.com
python main.py -u instagram.com
```

## Example Output
```
Strict-Transport-Security: Present
Content-Security-Policy: Present
X-Frame-Options: Present
X-Content-Type-Options: Missing
Referrer-Policy: Missing
Permission-Policy: Missing
Score: 3 / 6
C
```