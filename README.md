# Email Phishing Analyzer

A Python tool that reads an email file (.eml), checks it for phishing warning signs, and gives a risk score, a label, the reasons, the likely attacker motive, and advice.

## How it works
Each check adds points:
- Sender and Reply-To domains differ: 30
- A link points to a different domain than the sender: 25
- SPF/DKIM/DMARC failure in the headers: 20
- Urgency words in the subject: 15

Labels: 0-30 Safe, 31-60 Suspicious, 61+ Critical.

## How to run
1. Install Python 3.
2. Put an .eml file in the same folder.
3. In analyzer.py, set the file name in read_email("sample.eml").
4. Run: python analyzer.py

## Sample emails
- sample.eml: phishing example
- safe.eml: normal email
- legit.eml: legitimate email that contains the word "verify"

All sample emails are fake.

## Limitations
- Only plain-text emails are supported.
- Links on subdomains can be flagged by mistake.
- The motive is a rule-based guess.
- Keyword lists are small.

## Future improvements
- HTML email support
- Better domain matching
- Link reputation checks
- Daily statistics report

## About
[One or two sentences in your own words: that you built this while learning Python and phishing analysis, and used AI as a tutor.]
