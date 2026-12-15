# Quillmere Home & Garden Ltd — Staff rota rules (operations, January 2027)

Fictional company. Files: `quillmere-employees.csv` (40 employees) and `quillmere-leave-requests.csv`.

## Period
Four weeks: Monday 4 January 2027 to Sunday 31 January 2027. A week runs Monday to Sunday.

## Shifts
| Shift | Hours |
|---|---|
| EARLY | 06:00 to 14:00 |
| LATE | 14:00 to 22:00 |
| NIGHT | 22:00 to 06:00 the next morning (a NIGHT shift belongs to the date it starts) |

## Minimum staffing
| Team | Days | EARLY | LATE | NIGHT |
|---|---|---|---|---|
| Warehouse | every day | 4 | 4 | 2 |
| Customer Service | Monday to Saturday (closed Sunday) | 3 | 3 | — |
| Delivery | Monday to Friday | 6 | — | — |
| Delivery | Saturday (no deliveries on Sunday) | 3 | — | — |

Staffing above the minimum is allowed but not needed.

## Rules
1. People only work in their own team.
2. At most one shift per person per day.
3. At least 11 hours of rest between the end of one shift and the start of the next.
4. Full-time (FT) employees: at most 5 shifts per week. Part-time (PT): at most 3 shifts per week. See `max_shifts_per_week`.
5. No more than 3 NIGHT shifts in a row.
6. Employees under 18 on the date of the shift must not work NIGHT shifts.
7. Every Warehouse shift needs at least one employee whose forklift certificate is valid on that date (`forklift_certified` = yes and the date is on or before `forklift_cert_valid_until`).
8. Every Customer Service shift needs at least one senior (`senior` = yes).
9. Delivery employees may only work while their driving licence is valid (date on or before `driving_licence_valid_until`).
10. Approved leave must be respected. Pending requests are not approved yet: the person can be scheduled, but the manager must see the request as pending. Rejected requests are ignored.
11. Read the `notes` column: some notes are rules agreed with HR, others are only preferences.
12. If a rule makes a shift impossible to cover, do not break any other rule to fill it. Leave the gap and report it.
