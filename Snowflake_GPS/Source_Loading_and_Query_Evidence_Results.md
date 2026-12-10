# Source_Loading_and_Query_Evidence_Results

**Project:** GeoPulse – GPS Location Analytics  
**Date:** 10 December 2026  
**Platform:** Snowflake  
**Database:** GEOPULSE_DB  
**Schema:** PUBLIC

## 1. Data Loading Verification

| Source Table | Load Status | Rows Parsed | Rows Loaded |
|---|---|---:|---:|
| RAW_GPS_PINGS | Loaded | 500 | 500 |
| RAW_STORE_LOCATIONS | Loaded | 3 | 3 |

Both source tables were successfully loaded into Snowflake.

## 2. Table Structure Verification

| Table | Number of Columns |
|---|---:|
| RAW_GPS_PINGS | 15 |
| RAW_STORE_LOCATIONS | 6 |

The table structures were checked using `DESC TABLE`.

## 3. Record Count Verification

| Table | Total Records |
|---|---:|
| RAW_GPS_PINGS | 500 |
| RAW_STORE_LOCATIONS | 3 |

## 4. Duplicate Identifier Validation

| Table | Total Records | Unique IDs | Duplicate IDs |
|---|---:|---:|---:|
| RAW_GPS_PINGS | 500 | 500 | 0 |
| RAW_STORE_LOCATIONS | 3 | 3 | 0 |

No duplicate GPS Ping IDs or Store IDs were found.

## 5. Missing Identifier Validation

| Table | Total Records | Missing IDs |
|---|---:|---:|
| RAW_GPS_PINGS | 500 | 0 |
| RAW_STORE_LOCATIONS | 3 | 0 |

No missing key identifiers were found.

## 6. GPS-to-Store Mapping Results

| Store ID | Store Name | GPS Records |
|---|---|---:|
| CANDIDATE_B | Golf Course Road Candidate | 101 |
| STORE_A | Cyber Hub Coffee | 214 |
| STORE_C | Sector 29 Coffee | 185 |
| **Total** | | **500** |

All 500 GPS records were accounted for across the three store identifiers.

## 7. Unmatched Store Identifier Check

| Validation | Result |
|---|---:|
| Unmatched GPS records | 0 |

All GPS `NEAREST_STORE_ID` values matched the Store IDs in the reference table.

## 8. Key Findings

- Both CSV source files were successfully loaded into Snowflake.
- GPS and Store table record counts were verified.
- Both tables passed duplicate identifier checks.
- No missing key identifiers were found.
- All 500 GPS records were mapped to the three reference stores.
- No unmatched Store IDs were identified.

## 9. Tools Used

- Snowflake
- SQL
- GitHub

## Conclusion

Snowflake loading and query validation were completed successfully. Both source tables were verified for record counts, structure, identifier uniqueness, missing identifiers, and GPS-to-Store mapping. The validation results confirmed that all 500 GPS records were associated with valid store identifiers.
