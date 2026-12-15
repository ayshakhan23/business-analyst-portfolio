# 5. User Stories & Acceptance Criteria

## Epic 1: Self-service booking

**US-01 (FR-02, FR-03) – Must**
*As a resident, I want to see which rooms are free at any branch, so that I can book a suitable time without calling.*
- **Given** I am logged in, **when** I choose a date, room type and branch, **then** I see only free time slots.
- **Given** another resident has just booked a slot, **when** I refresh, **then** that slot no longer appears.
- **Given** two residents try to book the same slot at the same moment, **when** both submit, **then** only the first booking succeeds and the second user is offered alternatives.

**US-02 (FR-04) – Must**
*As a resident, I want an instant confirmation, so that I know my booking is secure.*
- **Given** I submit a valid booking, **when** it is saved, **then** I receive a confirmation email within 1 minute containing the room, branch, date, time and a cancel link.

**US-03 (FR-05, FR-06) – Must**
*As a resident, I want a reminder and an easy way to cancel, so that I don't forget or waste a room.*
- **Given** I have a booking, **when** it is 24 hours away, **then** I receive a reminder with a one-click cancel link.
- **Given** I cancel, **when** I confirm, **then** the slot becomes available to others immediately.

## Epic 2: Assisted booking

**US-04 (FR-07) – Must**
*As a frontline staff member, I want to book on behalf of a resident, so that people without internet access are not left out.*
- **Given** I am logged in as staff, **when** I enter a resident's card number, **then** I can create, change or cancel their bookings.
- **Given** I make a booking for a resident with no email, **when** it is saved, **then** I can print or read out the confirmation.

## Epic 3: Management and reporting

**US-05 (FR-08) – Should**
*As a Branch Manager, I want to set booking rules, so that rooms are shared fairly.*
- **Given** the maximum booking length is 3 hours, **when** a resident tries to book 4 hours, **then** the system explains the limit and suggests a valid booking.

**US-06 (FR-10) – Should**
*As a Branch Manager, I want monthly usage reports, so that I can plan staffing and justify funding.*
- **Given** I open the report, **when** I select a month and branch, **then** I see bookings, utilisation %, cancellations and no-shows by room, and can export to Excel.

## Prioritised backlog (MVP = Release 1)
| Story | Priority | Estimate (points) | Release |
|---|---|---|---|
| US-01 | Must | 8 | 1 |
| US-02 | Must | 3 | 1 |
| US-03 | Must | 5 | 1 |
| US-04 | Must | 5 | 1 |
| US-05 | Should | 3 | 2 |
| US-06 | Should | 5 | 2 |
