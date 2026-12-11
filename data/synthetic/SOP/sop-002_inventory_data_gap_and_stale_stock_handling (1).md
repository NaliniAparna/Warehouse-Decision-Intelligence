# SOP-002: Inventory Data Gap and Stale Stock Handling

- **Status:** Synthetic draft for research/testing; not an approved operational procedure
- **Category:** Data quality
- **Review cadence:** At every decision run
- **Process owner:** Data steward / inventory planner
- **Approver role:** Operations manager
- **Priority:** Critical
- **Version:** 0.1
- **Effective date:** 2025-06-01 (synthetic test metadata)

## Purpose
Provide a repeatable control for Warehouse Decision Intelligence experiments.

## Procedure
If no valid inventory interval covers the decision date, classify inventory as UNKNOWN rather than zero. Do not issue a high-confidence replenishment recommendation. Request a fresh stock snapshot, flag the affected product-store pair, and allow only a clearly labelled provisional estimate under an approved exception.

## Required audit fields
Decision ID; date/time; product; store; data coverage status; source dataset references; policy/SOP ID and version; assumptions used; recommendation; risk flags; reviewer; approval outcome; override reason.

## Research limitation
This document is synthetic and must not be represented as an organization's approved policy. Confirm local business rules before operational use.
