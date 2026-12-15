# 2. Stakeholder Analysis

## Stakeholder register
| Stakeholder | Interest / need | Influence | Interest | Engagement approach |
|---|---|---|---|---|
| Library Director (sponsor) | Better service, value for money | High | High | Manage closely: fortnightly briefing, decision log |
| Branch Managers (5) | Fewer conflicts, accurate reporting | High | High | Manage closely: requirements workshops, sign-off |
| Frontline staff | Less admin, easy tool | Medium | High | Keep informed and involved: observation, interviews, UAT |
| Residents (regular users) | Fast, easy booking | Low | High | Keep informed: survey, usability testing |
| Residents with low digital confidence | Can still book without the internet | Low | High | Keep involved: interviews, assisted booking retained |
| Community groups | Recurring bookings, larger rooms | Medium | Medium | Keep informed: focus group |
| ICT team | Security, integration, support | High | Medium | Keep satisfied: architecture and security review |
| Privacy officer | Compliance with privacy law | High | Low | Keep satisfied: privacy impact assessment |
| SaaS vendor | Clear requirements, smooth delivery | Medium | High | Manage via contract, SLAs and weekly check-ins |

## Power / interest grid
```mermaid
quadrantChart
    title Stakeholder power / interest
    x-axis Low interest --> High interest
    y-axis Low influence --> High influence
    quadrant-1 Manage closely
    quadrant-2 Keep satisfied
    quadrant-3 Monitor
    quadrant-4 Keep informed
    Library Director: [0.85, 0.9]
    Branch Managers: [0.8, 0.75]
    ICT team: [0.45, 0.8]
    Privacy officer: [0.3, 0.7]
    Frontline staff: [0.85, 0.45]
    Residents: [0.8, 0.2]
    Community groups: [0.55, 0.4]
```

## Elicitation plan
| Technique | Who | Purpose |
|---|---|---|
| Observation (2 hrs per branch) | Frontline staff | See the real booking process and workarounds |
| One-on-one interviews | Branch Managers, ICT, Privacy | Goals, constraints, risks |
| Requirements workshop | Branch Managers, staff champions | Agree future process and priorities |
| Online and paper survey | Residents | Preferences, barriers, accessibility needs |
| Document analysis | Booking spreadsheet, complaints log | Quantify problems |

## RACI
| Activity | Director | Branch Mgrs | BA | ICT | Vendor | Staff |
|---|---|---|---|---|---|---|
| Approve business case | A | C | R | C | – | I |
| Define requirements | I | A | R | C | C | C |
| Configure system | I | C | C | A | R | I |
| UAT | I | A | R | C | C | R |
| Training & go-live | I | A | C | C | R | R |
