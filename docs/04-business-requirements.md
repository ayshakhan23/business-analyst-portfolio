# 4. Business Requirements

## Functional requirements
| ID | Requirement | Priority (MoSCoW) | Objective |
|---|---|---|---|
| FR-01 | Residents can log in with their library card number and PIN | Must | OBJ-1 |
| FR-02 | The system shows live availability for all rooms across five branches | Must | OBJ-1, OBJ-2 |
| FR-03 | The system prevents two bookings for the same room and time | Must | OBJ-2 |
| FR-04 | Residents receive an instant confirmation by email (and SMS if chosen) | Must | OBJ-1 |
| FR-05 | Residents receive a reminder 24 hours before the booking | Must | OBJ-3 |
| FR-06 | Residents can cancel online, releasing the room immediately | Must | OBJ-3 |
| FR-07 | Staff can create, change and cancel bookings on behalf of residents | Must | OBJ-5 |
| FR-08 | Branch Managers can set booking rules (maximum length, advance limits, opening hours) | Should | OBJ-2 |
| FR-09 | Community groups can make recurring bookings, subject to approval | Should | OBJ-1 |
| FR-10 | Managers can view usage, no-show and cancellation reports by branch and room | Should | OBJ-4 |
| FR-11 | The system records no-shows and limits repeat no-shows | Could | OBJ-3 |
| FR-12 | Payment for commercial hire | Won't (phase 2) | – |

## Non-functional requirements
| ID | Requirement | Measure |
|---|---|---|
| NFR-01 Accessibility | Meets WCAG 2.2 Level AA | Independent accessibility audit before go-live |
| NFR-02 Usability | A first-time user can book in under 2 minutes | Usability test with 8 residents, including older users |
| NFR-03 Privacy | Collects only name, card number, email/phone; handled per Australian Privacy Principles | Privacy impact assessment approved |
| NFR-04 Security | Single sign-on for staff; data encrypted in transit and at rest; Australian data hosting | Vendor security assessment |
| NFR-05 Availability | 99.5% uptime during opening hours | Vendor SLA |
| NFR-06 Performance | Availability search returns in under 3 seconds | Load test |
| NFR-07 Mobile | Works on mobile phones and tablets | Tested on iOS and Android |
