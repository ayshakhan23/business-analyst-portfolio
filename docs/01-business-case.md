# 1. Project Brief & Business Case

## Problem statement
Residents can only book library rooms by phone, email or in person, and staff record bookings in a shared spreadsheet across five branches. This causes **slow confirmations (up to 3.4 business days by email)**, **127 double-bookings and 190 no-shows in six months**, and **283 hours of staff time** that could be spent on frontline services.

## Objectives
| ID | Objective | Measure | Target |
|---|---|---|---|
| OBJ-1 | Faster bookings for residents | Time from request to confirmation | Instant for 80% of bookings |
| OBJ-2 | Eliminate double-bookings | Double-bookings per six months | Zero |
| OBJ-3 | Reduce no-shows | No-show rate | Below 5% |
| OBJ-4 | Free up staff time | Staff hours on bookings | 50% reduction within 12 months |
| OBJ-5 | Inclusive access | Accessibility compliance | WCAG 2.2 AA; phone and in-person booking retained |

## Scope
**In scope:** online booking for all room types at five branches; staff admin view; automated confirmations and reminders; reporting.
**Out of scope:** payment for commercial hire (phase 2); event ticketing; integration with the library catalogue.

## Assumptions and constraints
- Residents use their existing library card number to log in.
- The solution must be a configurable SaaS product, not custom-built.
- Phone and walk-in booking must remain for people who cannot or prefer not to book online.
- Personal information must be handled in line with the Australian Privacy Principles and local privacy law.

## Options analysis
| Option | Description | Pros | Cons | Indicative cost (yr 1) |
|---|---|---|---|---|
| A. Do nothing | Keep phone, email and spreadsheet | No cost | Problems continue; staff time lost | $0 |
| B. Improve the spreadsheet | Shared calendar, booking rules | Low cost, quick | Still manual; double-bookings likely | $5k |
| **C. SaaS booking system** | Online self-service with admin view | Instant confirmation, no double-bookings, reminders cut no-shows, reporting | Licence cost, change for staff | **$28k** |
| D. Custom build | Build in-house | Fully tailored | High cost, long delivery, support burden | $150k+ |

## Benefits (estimate)
- **~300 staff hours a year** saved (from the [data analysis](../analysis/findings.md)), about $15k at a $50/hr loaded rate.
- Double-bookings eliminated: fewer complaints and better resident experience.
- Automated reminders expected to roughly halve no-shows, making about 95 more room sessions available every six months.

## Key risks
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Low adoption by older residents | Medium | High | Keep phone/in-person options; staff book on residents' behalf; simple design tested with users |
| Staff resistance to new process | Medium | Medium | Involve staff in design; train champions at each branch |
| Privacy breach | Low | High | Privacy impact assessment; vendor security review; minimal data collection |

## Recommendation
Proceed with **Option C: a configurable SaaS booking system**, delivered in two releases (MVP for meeting rooms and study pods, then the community hall and computer labs), with phone and in-person booking kept as assisted channels.
