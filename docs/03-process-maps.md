# 3. Current & Future State Process Maps

## Current state (as-is)
```mermaid
flowchart TD
    A[Resident phones, emails or visits] --> B[Staff member checks shared spreadsheet]
    B --> C{Room free?}
    C -- Unsure / spreadsheet out of date --> D[Call other branch or wait for colleague]
    D --> C
    C -- No --> E[Offer alternative by phone or email]
    E --> A
    C -- Yes --> F[Enter booking in spreadsheet]
    F --> G[Manually email or call to confirm]
    G --> H[Resident arrives or no-show]
    H --> I[No-show not recorded consistently]
```

### Pain points
| # | Pain point | Evidence |
|---|---|---|
| P1 | Confirmation is slow, especially by email | 3.4 business days on average |
| P2 | Spreadsheet edited by many people at once | 127 double-bookings in six months |
| P3 | No reminders | 10.6% no-show rate |
| P4 | Manual handling of every request | 283 staff hours in six months |
| P5 | No reliable reporting | Managers cannot see room use by branch |

## Future state (to-be)
```mermaid
flowchart TD
    A[Resident logs in with library card] --> B[Sees live availability across branches]
    B --> C[Selects room and time]
    C --> D[System checks rules and conflicts]
    D --> E[Instant confirmation by email/SMS]
    E --> F[Automatic reminder 24 hrs before]
    F --> G{Still attending?}
    G -- No --> H[One-click cancel, room released]
    G -- Yes --> I[Check in at branch]
    J[Resident without internet] --> K[Staff book on their behalf in same system]
    K --> D
```

## Gap analysis
| Capability | Current | Future | Gap / change needed |
|---|---|---|---|
| Availability | Spreadsheet, not real time | Live across branches | SaaS system, data migration |
| Confirmation | Manual email/call | Automatic | Configure templates |
| Reminders | None | Automatic | Configure SMS/email |
| Assisted booking | Phone/walk-in | Staff use admin view | Staff training |
| Reporting | None | Dashboard by branch/room | Configure reports |
