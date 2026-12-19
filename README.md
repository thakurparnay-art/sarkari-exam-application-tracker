# Sarkari Exam Application Tracker

A free, simple tracker for candidates applying to government jobs and entrance exams in India. It helps you keep all your applications, documents and deadlines in one place.

## Why use a tracker?

After applying to several recruitments, it is easy to forget:
- which forms you submitted,
- when admit cards are expected,
- when an answer key objection window closes,
- which documents are needed for the next stage.

A single table solves most of this.

## What is inside

| File | Purpose |
|---|---|
| [`templates/application_tracker.csv`](templates/application_tracker.csv) | One row per recruitment, with every stage |
| [`templates/document_checklist.md`](templates/document_checklist.md) | Documents commonly asked for in applications |
| [`templates/exam_day_checklist.md`](templates/exam_day_checklist.md) | Checks for admit card and exam day |
| [`LICENSE`](LICENSE) | Open-source licence |

## application_tracker.csv (template)

```csv
recruitment,official_website,registration_no,last_date_applied,fee_paid,admit_card_status,exam_date,answer_key_status,objection_last_date,result_status,next_stage,notes
,,,,,,,,,,
```

## document_checklist.md (template)

```markdown
- [ ] Recent photograph (as per size rules in the notification)
- [ ] Signature (as per size rules in the notification)
- [ ] Date of birth proof
- [ ] Educational certificates and mark sheets
- [ ] Category / caste certificate, if applicable and valid
- [ ] Identity proof
- [ ] Application confirmation and fee receipt
```

Always check the exact list in the official notification. Requirements differ between recruitments.

## How to use

1. Download or clone this repository.
2. Open the CSV in a spreadsheet app, or import it into Google Sheets.
3. Add a row whenever you apply for a recruitment.
4. Update the row when an admit card, answer key or result is released.

## Useful resources

- Latest government job notifications, results and answer keys explained in simple Hinglish: [LatestJobUpdate.com](https://latestjobupdate.com/)
- Admit card updates: [admit card section](https://latestjobupdate.com/category/admit-card/)
- Syllabus and exam pattern posts: [syllabus section](https://latestjobupdate.com/category/syllabus/)

Always apply through the official website of the recruiting body and confirm details in the official notification.

## More tracker files

| File | Purpose |
|---|---|
| [`templates/deadline_calendar.csv`](templates/deadline_calendar.csv) | One line per deadline (last date, admit card, objection, exam) so nothing is missed |
| [`templates/exam_prep_planner.md`](templates/exam_prep_planner.md) | Subject-wise preparation plan based on the official syllabus |
| [`templates/mock_test_log.csv`](templates/mock_test_log.csv) | Record mock test scores and weak sections |
| [`scripts/upcoming_deadlines.py`](scripts/upcoming_deadlines.py) | List upcoming deadlines from the calendar and show application status (Python 3, no extra packages) |
| [`examples/application_tracker_example.csv`](examples/application_tracker_example.csv) | Filled-in sample tracker (made-up example data) |
| [`examples/deadline_calendar_example.csv`](examples/deadline_calendar_example.csv) | Filled-in sample deadline calendar (made-up example data) |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to suggest improvements |
| [`.gitignore`](.gitignore) | Keeps personal filled-in copies and temporary files out of commits |

### Check upcoming deadlines

```bash
python3 scripts/upcoming_deadlines.py
# or with the sample data:
python3 scripts/upcoming_deadlines.py --applications examples/application_tracker_example.csv --calendar examples/deadline_calendar_example.csv --today 2026-12-19
```

Write dates as ``YYYY-MM-DD`` so the script can read them. It lists deadlines in the next 30 days, shows past dates not marked done, and counts applications by admit card, answer key and result status.


Released under the [MIT License](LICENSE).

## Contributing

Improvements to the templates are welcome through issues and pull requests.

## Licence

Released under the [MIT License](LICENSE).

## Disclaimer

This project is independent and is not connected to any government recruitment body.
