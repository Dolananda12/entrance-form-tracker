# 2027 entrance application form tracker

Checked 27 December 2026. This tracks whether each 2027 application/registration form is open, not exam dates. “Expected” dates are not a guarantee; use the official application link to confirm before applying.

| Exam / admission | Form status as of 27 Dec 2026 | Official application / status page |
|---|---|---|
| BITSAT 2027 (assuming “BTSAT” means BITSAT) | **Not open yet.** BITS says the form is expected live by **28 Dec 2026 (tentative)**. | [BITS First Degree admissions](https://admissions.bits-pilani.ac.in/FD/FD.html) |
| JEE Advanced 2027 | **Not open / registration dates not announced yet.** | [JEE Advanced official site](https://jeeadv.ac.in/) |
| COMEDK UGET 2027 | **Not open / application dates not announced yet.** The 2027 exam date notice is already posted, but it is not the application form. | [COMEDK official site](https://www.comedk.org/) |
| KCET / UGCET 2027 | **Not open / application notification not announced yet.** KEA’s 2027 syllabus page is not an application form. | [KEA official portal](https://cetonline.karnataka.gov.in/kea/) |
| PES University B.Tech 2027 | **Open.** PES’s 2027 registration portal is live; B.Tech applications use JEE Main and/or KCET scores. | [PES registration](https://admissions.pes.edu/registration/index.html) |
| IISER Aptitude Test (IAT) 2027 | **Not open / application dates not announced yet.** | [IISER Admissions 2027](https://www.iiseradmission.in/) |
| IIIT Hyderabad UGEE 2027 | **Not open / 2027 dates not announced yet.** The official UGEE page currently shows the closed 2026 cycle. | [IIIT Hyderabad UG admissions](https://ugadmissions.iiit.ac.in/) |
| IIIT Delhi B.Tech 2027 | **2027 schedule posted; applications not yet open as of 27 Dec.** Early Action deadline is 18 Jan 2027; check the live application link and schedule. | [IIIT-Delhi 2027 important dates](https://ia.iiitd.ac.in/ia-impdates-btech.html) |

## Quick use

Open entrance_tracker.html for the status cards and direct application links. Run run_entrance_tracker.ps1 and open http://127.0.0.1:8765 to enable the local scraper. The Refresh button fetches official pages and surfaces short text snippets; always verify the application state on the official page.

## Notes

- “BTSAT” was interpreted as **BITSAT**. Tell me if you meant a different test.
- The refresh scraper is a lightweight page fetcher, not a form-submission tool. It doesn’t enter personal details or pay fees.
- Exam dates are intentionally left out here because the requested tracker is about registration forms.
