# Friction Log: Week 27 (Phase 27)

**Project:** Mycroft — ECIS + Decision Scorecard
**Week:** December 27, 2026 – January 2, 2027

---

## 1. Focus
- **Visual exploration:** embedding maps, confusion matrices, an experiment tracker, and a what-if simulator.
- **Views for users:** company deep-dives, sector overviews, and an earnings calendar with risk scores.
- **Usability:** annotations, a data quality dashboard, a UI overhaul, and redesigned navigation.

## 2. What was tried, and what was expected
- **Navigation:** the existing structure was expected to absorb the new views.
- **Visualizations:** heavy views, such as embedding maps, were expected to load acceptably alongside the rest.
- **Embedding maps:** 2D projections were expected to make transcript clusters easy to read.

## 3. Points of resistance, and next steps taken
- **Too many views to navigate (load-bearing):** finding things became the main usability problem.
  - **Fix:** hierarchical menus, breadcrumbs, and cross-view links, with shared filters across views.
- **Heavy views were slow:** the visualization-heavy views needed performance optimization.

## 4. AI and other contributions
- **Videos:** the concept, ideas, narration, and direction are original work. Claude assembled them using the video generation tool created by Humanitarians AI.
- **Claude artifact:** What-If Prediction Playground.

## 5. Understood now, and still unresolved
- **Understood:**
  - Once a system has this many capabilities, usability matters as much as the models.
  - What-if tools make the model's behavior visible to people who don't read code.
- **Unresolved:**
  - None