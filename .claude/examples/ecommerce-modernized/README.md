# Ecommerce Modernized Example

This sample system is intentionally realistic and intentionally flawed.

It gives the skills a shared test target with enough detail for architecture, dependency, ownership, SLA, tiering, and risk reviews.

## Files

- `system-overview.md`: product, users, business goals, and availability expectations
- `service-inventory.md`: service list, dependencies, teams, and hot paths
- `operations-and-incidents.md`: incidents, operational practices, and known failure patterns
- `architecture-decisions.md`: current design choices, debt, and pending questions

## Seeded Review Themes

The example intentionally contains:

- customer-visible paths that fail too hard on dependency outages
- false independence between components
- unclear ownership boundaries
- missing or weak service contracts and internal commitments
- high-severity data risks
- good candidates for Game Day exercises

The point is not to "guess the answer key." The point is to see whether the skills find the important issues and explain them in a way a software architect would trust.
