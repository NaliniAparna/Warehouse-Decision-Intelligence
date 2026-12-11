# SOP-006: Demand Forecast Review and Override

- **Status:** Synthetic draft for research/testing; not an approved operational procedure
- **Category:** Forecasting
- **Review cadence:** Weekly; before replenishment cycle
- **Process owner:** Demand planner
- **Approver role:** Planning manager
- **Priority:** High
- **Version:** 0.1
- **Effective date:** 2025-06-01 (synthetic test metadata)

## Purpose
Provide a repeatable control for Warehouse Decision Intelligence experiments.

## Procedure
Compare model output with naive and moving-average baselines on chronological holdout periods. Review sparse product-store histories, promotions, calendar effects and stock-availability limitations. Record any manual override, reason, reviewer and date. Do not describe observed sales as unconstrained demand.

## Required audit fields
Decision ID; date/time; product; store; data coverage status; source dataset references; policy/SOP ID and version; assumptions used; recommendation; risk flags; reviewer; approval outcome; override reason.

## Research limitation
This document is synthetic and must not be represented as an organization's approved policy. Confirm local business rules before operational use.
