# 7. User Acceptance Testing (UAT) Plan

## Purpose
Confirm that Release 1 meets the agreed business requirements and is ready for go-live.

## Entry criteria
- System configured and passed vendor system testing
- Test environment loaded with realistic (anonymised) data
- Testers trained; test cases approved by Branch Managers

## Exit criteria
- 100% of Must-have test cases passed
- No open Critical or High defects; Medium defects have an agreed fix date
- Accessibility audit passed (WCAG 2.2 AA)
- Business sign-off from Branch Managers and the Library Director

## Test cases (extract)
| ID | Requirement | Scenario | Expected result | Tester |
|---|---|---|---|---|
| TC-01 | FR-01 | Resident logs in with valid card and PIN | Dashboard displayed | Resident volunteer |
| TC-02 | FR-02 | Search meeting rooms at Belconnen for next Tuesday | Only free slots shown | Frontline staff |
| TC-03 | FR-03 | Two testers book the same slot at the same time | One succeeds, other offered alternatives | BA + staff |
| TC-04 | FR-04 | Make a valid booking | Confirmation email within 1 minute with all details | Resident volunteer |
| TC-05 | FR-05 | Booking set for tomorrow | Reminder sent 24 hours before | BA |
| TC-06 | FR-06 | Cancel via email link | Slot immediately available | Frontline staff |
| TC-07 | FR-07 | Staff book for a resident with no email | Booking saved; confirmation can be printed | Frontline staff |
| TC-10 | NFR-01 | Complete a booking using keyboard only and a screen reader | Booking completed without a mouse | Accessibility tester |
| TC-11 | NFR-03 | Review data collected at booking | Only name, card number and contact details stored | Privacy officer |

## Defect management
| Severity | Definition | Target fix |
|---|---|---|
| Critical | Blocks booking for all users | Before go-live, within 24 hours |
| High | Major function fails, no workaround | Before go-live |
| Medium | Function fails, workaround exists | Agreed date |
| Low | Cosmetic | Backlog |

Defects are logged in Jira with steps to reproduce, screenshots, severity and the linked requirement ID.
