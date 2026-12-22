# A build report without an account

The "I built it" form on GitHub needs a free account, which many families do not have. The site can link to a second
form that the owner runs on a form service of their choice. This page says what that form should ask.

1. Make a form with the questions below. Ask for **no name, no email address and no photo**, and switch off "collect
   email addresses" or any required sign-in.
2. Read what the form service does with the answers, and where it keeps them. The site says "It asks for no name and
   no email": the form must keep that promise.
3. Put its address (https, without a `?` part) in `report_form` in `site-src/site.yaml`, then run `make site` and
   `make site-check`. The link appears on all six language pages. Empty the value and it is gone.

| # | question | type | needed |
|---|---|---|---|
| 1 | Which adventure? (the code on the cover, for example MA-2) | short text | yes |
| 2 | Which language did you use? | choice: Italian, English (US), English (British), French, Spanish, German | yes |
| 3 | Printer make and model | short text | no |
| 4 | Did you change any slicer settings? Which? | short text | no |
| 5 | Did any part fail to print? Which one? | short text | no |
| 6 | Did the parts fit together? | choice: Yes / Yes, with fixes / No | yes |
| 7 | **Did you see what the booklet said you would see?** | choice: Clearly / Only just / No | yes |
| 8 | How long was the session with your child? | short text | no |
| 9 | How old was your child? (age only) | short text | no |
| 10 | What failed, or confused you? | long text | no |
| 11 | Did anything seem unsafe? | long text | no |

Question 7 matters most: no desk review can answer it. An answer to question 11 is handled like the "A safety concern"
form: before anything else.
