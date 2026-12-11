# SOP-005: Returns and Negative Sales Treatment

- **Status:** Synthetic draft for research/testing; not an approved operational procedure
- **Category:** Demand data
- **Review cadence:** At each data refresh
- **Process owner:** Demand analyst
- **Approver role:** Analytics lead
- **Priority:** High
- **Version:** 0.1
- **Effective date:** 2025-06-01 (synthetic test metadata)

## Purpose
Provide a repeatable control for Warehouse Decision Intelligence experiments.

## Procedure
Retain return rows with their original sign and return flag. For the observed-sales forecasting baseline, document whether returns are excluded from gross demand or reported separately. Do not infer return reasons when the field is missing. Publish gross sales, returns and net sales separately where feasible.

## Required audit fields
Decision ID; date/time; product; store; data coverage status; source dataset references; policy/SOP ID and version; assumptions used; recommendation; risk flags; reviewer; approval outcome; override reason.

## Research limitation
This document is synthetic and must not be represented as an organization's approved policy. Confirm local business rules before operational use.
