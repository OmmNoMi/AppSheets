# Learnings — BLR World HRMS (Orbit)
> Reusable patterns discovered in this project.
> Antigravity reviews this after each session and promotes entries to `_Patterns/`.

---

## Pending Promotion to _Patterns/
*(Items here have not yet been added to the global pattern library)*

| # | Category | Summary | Promoted? |
|---|---------|---------|-----------|
| 1 | Geofencing | GPS check-in offset validation using HERE() against AppSetting coordinates | No |
| 2 | Performance Reviews | Weighted multi-cycle performance scoring on employee profile | No |
| 3 | Automations | Cross-Table Reference Sync Pattern (AppUser.ID sync to Employee) | No |
| 4 | Leave Management | Approved Leave Cascading Deletion & Balance Resync via Composite Action | No |
| 5 | Performance Reviews | 2-Layer Bulk Creation Idempotency & Probation Inclusion Protocol | No |
| 6 | Data Visibility | Line Manager Dual-Ref Matching Invariant (AppUser.ID vs Employee.ID) | No |
| 7 | Leave Management | Decoupled Physical Ledger Reconciliation (PendingRow Guard & LeaveUsed Delta) | No |
| 8 | Performance Reviews | Project-Wise Lifecycle Initiation Guard | No |
| 9 | User Management | Onboarding Sequence & AppSheet Whitelist Protocol | No |
| 10 | Leave Management | 2-Step Inline Sync Pattern (PendingRow Clear & Quota Recalculation) | No |
| 11 | Performance Reviews | First-Entry Lock (ISBLANK) Governance & Manager Reset Protocol | No |

---

## Already Promoted
*(Items confirmed moved to _Patterns/PATTERNS_INDEX.md)*

| Pattern ID | Summary | Date Promoted |
|-----------|---------|--------------|
| FP-003 | Creation-only editability for pre-filled columns | 2026-06-02 |
| UX-004 | Dependent field auto-compute with conditional override | 2026-06-02 |

---

## Entries

### Geofencing: GPS check-in offset validation using HERE()
**Problem**: Prevent employees from logging check-ins/outs away from the physical office location (Dubai headquarters) while keeping coordinates configurable without hardcoding.
**Solution**: Fetch geofence target coordinates from `AppSetting` system table. Calculate distance using AppSheet's `DISTANCE()` function. Set status to "Invalid GPS" if they exceed the radius.
**AppSheet Config**:
- Table: `AttendanceDaily`
- Column: `CheckInOffset` (Decimal)
  - Formula: `DISTANCE([CheckInLocation], LATLONG(DECIMAL(LOOKUP("DubaiOfficeLatitude", "AppSetting", "ID", "Value")), DECIMAL(LOOKUP("DubaiOfficeLongitude", "AppSetting", "ID", "Value"))))`
- Column: `CheckInStatus` (Enum)
  - Initial Value: `IF([CheckInOffset] > DECIMAL(LOOKUP("AllowedRadiusMeters", "AppSetting", "ID", "Value")), "Invalid GPS", "On-Time")`
**Tested**: Yes
**Reusable**: Yes (promote to _Patterns)

---

### Performance Reviews: Weighted performance review score across cycles
**Problem**: Combine Mid-Year (30% weight) and Annual Appraisal (70% weight) scores from separate cycles into a final yearly rating on the employee's profile.
**Solution**: Virtual columns on `Employee` query `ManagerEvaluation` for each cycle type and calculate a weighted average.
**AppSheet Config**:
- Table: `Employee`
- Column: `ReviewMidYearScore` (Virtual Decimal)
  - Formula: `ANY(SELECT(ManagerEvaluation[FinalRating], AND([EmployeeID] = [_THISROW].[ID], [ReviewCycleID].[Type] = "Mid-Year", [ReviewCycleID].[Status] = "Closed")))`
- Column: `ReviewAnnualScore` (Virtual Decimal)
  - Formula: `ANY(SELECT(ManagerEvaluation[FinalRating], AND([EmployeeID] = [_THISROW].[ID], [ReviewCycleID].[Type] = "Annual", [ReviewCycleID].[Status] = "Closed")))`
- Column: `ReviewOverallScore` (Virtual Decimal)
  - Formula: `IFS(AND(ISNOTBLANK([ReviewMidYearScore]), ISNOTBLANK([ReviewAnnualScore])), ([ReviewMidYearScore] * 0.3) + ([ReviewAnnualScore] * 0.7), ISNOTBLANK([ReviewAnnualScore]), [ReviewAnnualScore], ISNOTBLANK([ReviewMidYearScore]), [ReviewMidYearScore])`
**Tested**: Yes
**Reusable**: Yes

---

### Automations: Cross-Table Reference Sync Pattern
**Problem**: Writing a child or related record's ID back to the parent table automatically upon creation to establish a two-way reference (e.g., auto-filling `Employee.AppUserID` when `AppUser` is created).
**Solution**: Create a field-update action on the parent table (e.g. `Employee`) to pull the related ID using a `SELECT` formula. Create a trigger action on the child table (e.g. `AppUser`) that executes the parent action on `LIST([ParentRef])`. Create a bot on the child table that runs the trigger action on `ADDS_ONLY`.
**AppSheet Config**:
- Parent Action (`Employee.Update_AppUserID`):
  - Do this: Set the values of some columns in this row
  - Column: `AppUserID` = `ANY(SELECT(AppUser[ID], [Employee] = [_THISROW].[ID]))`
- Child Action (`AppUser.Trigger_Employee_Update_AppUserID`):
  - Do this: Execute an action on a set of rows
  - Referenced Table: `Employee`
  - Referenced Rows: `LIST([Employee])`
  - Action to Execute: `Update_AppUserID`
- Bot:
  - Event: `ADDS_ONLY` on `AppUser`
  - Condition: `ISNOTBLANK([Employee])`
  - Action: Run Child Action `Trigger_Employee_Update_AppUserID`
**Tested**: Yes
**Reusable**: Yes

---

### Leave Management: Approved Leave Cascading Deletion & Balance Resync
**Problem**: Allow HR/Admins to permanently delete approved Leave Applications, WFH, and Remote Work requests (including past leaves from 15+ days ago). Deletion must cascade to delete all generated `AttendanceDaily` rows and immediately trigger ledger balance recalculation on `LeaveAllocation` without corrupting production or relying on asynchronous bots that fail on deleted row references.
**Solution**: Orchestrate a 4-step client-side Composite Action executed directly on `AttendanceRequest` before row removal:
1. `REF_ACTION` targeting `AttendanceDaily` deletes all records matching `[Employee]` between `[StartDate]` and `[EndDate]` where `[Status] = "On Leave"`.
2. Existing `Sync this LeaveAllocation Action - 1` touches the employee's `LeaveAllocation` record, prompting reactive VC balance recalculation.
3. Existing `Sync this AttendanceRequest Action - 1` touches other requests for that employee.
4. `DELETE_RECORD` deletes the `AttendanceRequest` row itself.
**AppSheet Config**:
- Action: `Delete_Approved_Leave` (Composite on `AttendanceRequest`)
- Condition: `=AND([Status] = "Approved", IN([RequestType], {"Leave Application", "Work From Home", "Remote Work"}), ISNOTBLANK(INTERSECT({"U_People_Admin", "U_System_Admin"}, SPLIT(ANY(Me[Roles]), ","))))`
**Tested**: Yes (1,000 automated stress-test iterations passed)
**Reusable**: Yes

---

### AppSheet Platform Engine Constraints: Deletes_Only Bot Limitations
- **`[_THISROW_BEFORE]` in Data Actions is Illegal**: In AppSheet expression evaluation, `[_THISROW_BEFORE]` is strictly restricted to email/push notification templates and Bot event conditions. Using `[_THISROW_BEFORE]` inside any Data Action formula (e.g. `FILTER(...)`, `SELECT(...)`) triggers the fatal error: `Unable to find column '_THISROW_BEFORE'`. Because child rows cannot be dynamically selected post-delete in actions, cascading child deletions MUST be triggered prior to parent row removal using a Composite Action.
- **Process Action Exclusivity**: AppSheet's C# backend enforces a 1-to-1 relationship between an Action and an AppProcess: `"More than one process references action '...'"` triggers if two processes reference the same action name.


---

### Performance Reviews: 2-Layer Bulk Creation Idempotency & Multi-Phase De-duplication
**Problem**: Bulk creation actions (`REF_ACTION` -> `ADD_RECORD_TO`) generate duplicate `ReviewEmployee` and `ReviewEvaluations` records when admins re-trigger cycle actions or add employees late. In addition, `Confirmed`-only filters erroneously exclude staff currently on Probation.
**Solution**: Enforce a 2-layer defense:
1. Source Candidate Filter: Exclude existing records with `NOT(IN([ID], SELECT(ReviewEmployee[Employee], [Cycle] = [_THISROW].[ID])))` and include `{"Confirmed", "Probation"}`.
2. Target Action Guard: Enforce `COUNT(FILTER(...)) = 0` on the worker action.
3. Multi-Phase Lifecycle: Scope evaluation generation de-duplication dynamically by `[Type]` (`Cycle_Mid` vs `Cycle_Annual`) so that completed Mid-Year reviews do not block subsequent Annual evaluations.
**AppSheet Config**:
- Table: `ReviewCycles` -> Actions: `Action for InputCycleEmployee`, `Action for CreateReviewEmployee`
  - Formula: `=FILTER("Employee", AND(IN([Status], {"Confirmed", "Probation"}), [Project] = [_THISROW].[Input_Project], NOT(IN([ID], SELECT(ReviewEmployee[Employee], [Cycle] = [_THISROW].[ID])))))`
- Table: `Employee` -> Action: `CreateEmployeeReview`
  - Condition: `=AND(ISNOTBLANK([Input_Cycle]), COUNT(FILTER("ReviewEmployee", AND([Cycle] = [_THISROW].[Input_Cycle], [Employee] = [_THISROW].[ID]))) = 0)`
- Table: `ReviewEmployee` -> Bot `ReviewEvaluationsCreation` Steps `InputReviewEvaluation` & `CreaterReviewEvaluation`
  - Referenced rows: `=FILTER("ReviewObjective", AND([Cycle] = [_THISROW].[Cycle], OR(ISBLANK([EmployeeReview]), [EmployeeReview] = [_THISROW].[Employee]), NOT(IN([ID], SELECT(ReviewEvaluations[Objective], AND([EmployeeReview] = [_THISROW].[ID], [Type] = IFS([_THISROW].[Status] = "Approved_Obj_Setting", "Cycle_Mid", [_THISROW].[Status] = "Approved_Realignment", "Cycle_Annual")))))))`
**Tested**: Yes (5/5 automated TDD test cases passed)
**Reusable**: Yes (promote to _Patterns)

---

### Data Visibility: Line Manager Dual-Ref Matching Invariant
**Problem**: Line managers (e.g. Jessica) see empty direct-report lists in Team Reviews because `ReportingOfficer` stores `AppUser[ID]` while the slice filter was hardcoded to `=ANY(Me[Employee])` (Employee table ID).
**Solution**: Apply the Dual-Match Invariant across all line-manager slices and navigation filters:
`OR([Employee].[ReportingOfficer] = ANY(Me[ID]), [Employee].[ReportingOfficer] = ANY(Me[Employee]))`.
**AppSheet Config**:
- Slice: `MyTeamReview` (Table: `ReviewEmployee`)
  - Row filter condition: `=OR([Employee].[ReportingOfficer] = ANY(Me[ID]), [Employee].[ReportingOfficer] = ANY(Me[Employee]))`
- Table: `AppViews` -> Column: `AppLink`
  - Applied inside all `Team...` branches of the `SWITCH([Group], ...)` formula.
**Tested**: Yes (Live verified via `jessica@blr-world.com` view preview showing Joanna, Rowan, Dinali, and Lojain).
**Reusable**: Yes (promote to _Patterns)

---

### Leave Management: Decoupled Physical Ledger Reconciliation (PendingRow Guard & LeaveUsed Delta)
**Problem**: Inayat Patel observed that after his November leave request was approved, his annual leave balance was not deducted. In Orbit, `AttendanceDaily` rows are generated asynchronously, while `LeaveAllocation[Used]` and `LeaveAllocation[Available]` are physical columns that only recompute when touched. Chaining row creation and ledger updates on the "Approve" button causes client timeouts.
**Solution**:
1. Implement a scheduled / background bot on `AttendanceRequest` that only triggers `Sync_AttendanceRequest` when `[Status] = "Approved"` AND `[PendingRow] = 0` (ensuring daily attendance rows exist).
2. Implement a reactive Data-Change bot (`Updates Only`) on `AttendanceRequest` that triggers `Action for Sync Leave Allocation at the end` only when `[_THISROW_BEFORE].[LeaveUsed] <> [_THISROW_AFTER].[LeaveUsed]`.
3. Provide inline user-facing `Sync` action buttons on both `AttendanceRequest` and `LeaveAllocation` so users/admins can manually force ledger reconciliation immediately if network latency delays background sync.
**AppSheet Config**:
- Bot 1: Event Scheduled Daily, `FILTER("AttendanceRequest", AND([Status] = "Approved", [PendingRow] = 0, [RequestType] = "Leave Application", [EndDate] >= (TODAY() - 60)))`, Action: `Sync Attendance Request at the end Action - 1`.
- Bot 2: Event Data Change (Updates Only), Condition: `AND([Status] = "Approved", ISNOTBLANK([LeaveAllocation]), [_THISROW_BEFORE].[LeaveUsed] <> [_THISROW_AFTER].[LeaveUsed])`, Referenced Rows: `LIST([LeaveAllocation])`, Action: `Sync_LeaveAllocation`.
**Tested**: Yes
**Reusable**: Yes (promote to _Patterns)

---

### Performance Reviews: Project-Wise Lifecycle Initiation Guard
**Problem**: Employee Maha AlDosari opened her Objectives / Evaluation and saw a blank screen with "No items", causing the client to report a system malfunction.
**Root Cause**: Orbit generates employee performance review records strictly Project-by-Project (`[Project] = [_THISROW].[Input_Project]`). Admin had not initiated the "Create Project Employee Review" action for Maha's assigned project, so no review rows existed.
**Solution**:
1. Clarify the Project-wise initiation workflow: Admin must navigate to Performance Cycle > Open Cycle > Click top-right "Create Project Employee Review" > Select Project > Save.
2. Provide step-by-step video guidance in the in-app Resources module (`view=Resources_Detail`) demonstrating the Admin generation step and Reporting Officer objective unlocking workflow.
**Tested**: Yes
**Reusable**: Yes
---

### User Management: Onboarding Sequence & AppSheet Whitelist Protocol
**Problem**: Newly onboarded employee Haifa Abdulaziz received "Access Denied" upon login.
**Root Cause**: Employee profile was transitioned to Onboarding before Work Email was populated. System automation generated `AppUser` using personal Hotmail address. Because the user attempted to sign in with their corporate work email, OAuth and `USEREMAIL()` matching failed. Furthermore, subdomains (e.g. `@asm.blr-world.com`) require explicit AppSheet Share authorization.
**Solution**:
1. Strictly enforce onboarding sequence: Work Email must be added and saved before status is changed to Onboarding.
2. In AppSheet Editor, verify that the employee's work email/subdomain is authorized under Share > Users.
**Tested**: Yes
**Reusable**: Yes (promote to _Patterns)

---

### Leave Management: 2-Step Inline Sync Pattern (PendingRow Clear & Quota Recalculation)
**Problem**: Approved leaves showed 0 days in `LeaveUsed` and failed to deduct from the available balance because `PendingRow` was non-zero.
**Solution**:
1. Step 1: User or admin taps the inline Sync button (🔄) next to `LastEditOn` on `AttendanceRequest`. This forces attendance calculation, clearing `PendingRow` from $N$ to 0 and calculating `LeaveUsed`.
2. Step 2: User taps the inline Sync button (🔄) next to `LastEditBy`. This triggers `Sync_LeaveAllocation` to deduct approved days from the employee's master balance within 10–20 seconds.
**Tested**: Yes
**Reusable**: Yes (promote to _Patterns)

---

### Performance Reviews: First-Entry Lock (ISBLANK) Governance & Manager Reset Protocol
**Problem**: A line manager (Aaron Ashworth) requested full backend/developer access to Orbit to reset evaluations when employees accidentally submit incomplete remarks or incorrect scores via sliders.
**Root Cause**: `ReviewEvaluations` columns (`SelfRating`, `SelfRemarks`, `ManagerRating`, `ManagerRemarks`) use `Editable_If: =ISBLANK([_THIS])` by design to prevent post-submission tampering.
**Solution**:
1. Never grant end-users or managers direct AppSheet Editor access.
2. Instead, build governed role-based reset actions (visible only to Reporting Officers or Admins) that clear target cells, or perform resets via backend sheet edits.
**Tested**: Yes
**Reusable**: Yes (promote to _Patterns)

