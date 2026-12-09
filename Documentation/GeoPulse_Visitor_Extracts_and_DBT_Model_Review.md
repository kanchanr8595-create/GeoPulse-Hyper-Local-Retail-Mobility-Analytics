# GeoPulse – Visitor Extracts and dbt Model Review

## Objective

Prepare store-wise and hourly visitor extracts, confirm store identifiers, and review dbt models to ensure consistent DeviceID usage across the GeoPulse project.

## Planned Activities

### 1. Store-wise Visitor Extracts
- Analyse GPS records based on store identifiers.
- Generate visitor counts for each store.
- Verify the store identifiers against the store reference table.
- Prepare store-wise visitor summaries.

### 2. Hourly Visitor Extracts
- Analyse GPS activity based on timestamp and hour.
- Calculate visitor counts for each hour.
- Identify hours with higher and lower visitor activity.
- Prepare hourly visitor summary results.

### 3. Store Identifier Verification
- Review store IDs in the GPS dataset.
- Compare them with the store reference table.
- Check for missing, duplicate or unmatched store identifiers.
- Confirm consistency between the datasets.

### 4. dbt Model Review
- Review the existing dbt models.
- Check whether `DeviceID` is used consistently across relevant models.
- Verify column naming and identifier references.
- Identify any inconsistencies that may require correction.

## Tools and Technologies
- Snowflake
- SQL
- dbt
- GitHub

## Expected Outcomes
- Store-wise visitor extracts.
- Hourly visitor extracts.
- Verified store identifiers.
- Reviewed dbt models for consistent DeviceID usage.
- Organized SQL scripts and query results for GitHub documentation.

## Current Status

**Planned** – Store-wise and hourly visitor analysis, store identifier verification, and dbt model review are scheduled for the next work session.

## Conclusion

These activities will help establish consistent store and device identifiers while preparing visitor activity summaries for further GeoPulse location analytics.
