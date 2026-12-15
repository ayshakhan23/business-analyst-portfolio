# Business Analyst Portfolio – Community Library Room Booking Redesign

**Author:** Aysha Ijaz Khan · Canberra, ACT · [ayshakhan23@gmail.com](mailto:ayshakhan23@gmail.com)

### 🔗 [Open the live interactive dashboard](https://business-analyst-portfolio-nnacfiknejzut3dbn8tb8m.streamlit.app/)

This repository is an end-to-end **business analysis case study**. It shows how I take a business problem from discovery to a tested, adopted solution, producing the artefacts a Business Analyst delivers on a real project.

> **Note:** The organisation, data and stakeholders are **fictional** and were created for this portfolio. The methods, templates and analysis are the same ones I have used on real digital transformation projects.

## The scenario

*Capital Region Community Library* (fictional) runs five branches. Residents book meeting rooms, study pods, a community hall and computer labs by **phone, email or walk-in**. Staff record bookings in a shared spreadsheet. The result is slow confirmations, double-bookings, no-shows and hours of staff time.

The library asked for a business analysis to answer one question: **should we move to an online self-service booking system, and what must it do?**

## Headline findings (from the data analysis)

| Measure (Jan–Jun 2026, synthetic data) | Result |
|---|---|
| Booking enquiries | 1,800 |
| Staff time spent on bookings | **283 hours** |
| Average time to confirm (email) | **3.4 business days** |
| Double-bookings | **127** (7.1%) |
| No-shows | **190** (10.6%) |
| Estimated staff time saved by self-service | **~300 hours a year** |

![Days to confirm by channel](images/days_to_confirm_by_channel.png)

## Interactive dashboard

**Live app:** [https://business-analyst-portfolio-nnacfiknejzut3dbn8tb8m.streamlit.app/](https://business-analyst-portfolio-nnacfiknejzut3dbn8tb8m.streamlit.app/)

An interactive Streamlit dashboard lets you filter the booking data by branch, channel and room type, and test the business case with a "what if" slider for how many bookings move to self-service.

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## What's in this repository

| # | Artefact | What it shows |
|---|---|---|
| 1 | [Project brief & business case](docs/01-business-case.md) | Problem statement, objectives, scope, options analysis, benefits, recommendation |
| 2 | [Stakeholder analysis & RACI](docs/02-stakeholder-analysis.md) | Stakeholder register, power/interest grid, engagement plan, RACI |
| 3 | [Current & future state process maps](docs/03-process-maps.md) | As-is and to-be BPMN-style flows (Mermaid), pain points, gap analysis |
| 4 | [Business requirements (BRD)](docs/04-business-requirements.md) | Functional and non-functional requirements, including accessibility (WCAG 2.2 AA) and privacy |
| 5 | [User stories & acceptance criteria](docs/05-user-stories.md) | Epics, user stories in Given/When/Then format, MoSCoW priorities |
| 6 | [Requirements traceability matrix](docs/06-traceability-matrix.csv) | Objective → requirement → user story → test case |
| 7 | [Data analysis](analysis/findings.md) and [interactive dashboard](streamlit_app.py) | Python and Streamlit analysis of booking data to build the evidence base |
| 8 | [UAT test plan & test cases](docs/07-uat-test-plan.md) | Entry/exit criteria, test cases, defect process |
| 9 | [Change, training & benefits tracking](docs/08-change-and-benefits.md) | Change impact, training plan, benefits realisation measures |

## Skills demonstrated

- **Elicitation:** interviews, workshops, observation, document analysis, surveys
- **Process analysis:** current-state and future-state mapping, pain points, gap analysis
- **Requirements:** BRD, user stories, acceptance criteria, MoSCoW, traceability
- **Data analysis:** Python (pandas, matplotlib, Plotly) and an interactive Streamlit dashboard to quantify problems and estimate benefits
- **Business case:** options analysis, cost/benefit, risks, recommendation
- **Delivery:** Agile backlog, UAT, change management, benefits realisation
- **Standards:** BABOK-aligned techniques, WCAG 2.2 accessibility, Australian Privacy Principles

## Run the analysis

```bash
pip install -r requirements.txt
python analysis/generate_data.py   # creates the synthetic dataset
python analysis/analyse.py         # creates findings.md and the charts in /images
```

## About me

I am a Canberra-based business analyst and digital delivery professional with 15+ years' experience, including eight years at a central bank, where I led the revamp of a public website of more than 3,000 pages, gathered requirements in workshops, managed a vendor against SLAs and KPIs, and ran Agile delivery in Jira. I hold a Master of Science in Computer Science and have completed PMP training.
