# OmmNoMi AppSheet Workspace Rules

These rules apply to ALL tasks in this workspace. Any agent working here MUST follow them automatically, without waiting to be asked.

---

## Brand Rules

### B1. The Plain Text Identity (Mandatory Spelling)
* Never write the company name in lowercase, all caps, or other styles.
* It **must always** be spelled exactly as: **`OmmNoMi`**
* This CamelCase rhythm preserves the visual weight of our "Next-gen Integration" (N & i) and "Operational Management" (O & M) pillars.

### B2. Vibrant Color Palette & Hex Codes
When styling user interfaces, custom HTML components, or PDF reports, use the following exact hex codes:
* **Blue (Ethical & Excellence):** `#4285F4`
* **Green (Ecological & Equity):** `#34A853`
* **Red (Entrepreneurial):** `#EA4335`
* **Yellow (Enthusiasm):** `#FBBC05`
* **Purple (Empowerment):** `#673AB7`

### B3. Typography
* **Headings:** Modern, bold, geometric Sans-Serif (`Roboto`, `Open Sans`, or `Google Sans`).
* **Body Text:** Clean, highly legible serif (`Roboto Serif` or standard serif font stacks).

### B4. Visual Assets Directory
All raw brand images (logo icons, variations, and banners) are stored in this repository at:
* **Brand Assets Directory:** `.agents/brand/`
* **Mandatory Official Logo:** `.agents/brand/ommnomi_logo.png`
* **Detailed Guidelines:** [OMMNOMI_BRAND.md](.agents/brand/OMMNOMI_BRAND.md)

> Use **repository-relative paths** when referencing brand assets. Never hardcode absolute OS paths.

### B6. Mandatory Lifetime Logo Rule & Zero Duplicate Wordmark
* The official full-color horizontal lockup logo (`.agents/brand/ommnomi_logo.png`) is the **exclusive, mandatory logo** for all documents, reports, headers, and footers.
* Never substitute with third-party logos, outdated icons, or generic placeholders.
* **ZERO DUPLICATE WORDMARK (STRICTLY FORBIDDEN)**: The official logo image already incorporates the brand icon and the complete typography "OmmNoMi Automation LLP". **Strictly NEVER** place inline brand text (`<span class="wm">...</span>` or `OmmNoMi Automation LLP`) beside `ommnomi_logo.png`. Doing so produces an amateur, redundant double logo (`[OmmNoMi Automation LLP] OmmNoMi Automation LLP`). Headers and heroes must contain ONLY the `<img>` tag.


### B5. Documentation Style Guide (SRS, Audits, Work Updates)
All OmmNoMi documents must follow a strict, professional layout protocol:
* **Header Structure:** Every document begins with a clean header showing ONLY the official OmmNoMi full-color horizontal lockup logo image (`<img class="logo-img" src="../../.agents/brand/ommnomi_logo.png" alt="OmmNoMi Automation LLP" />`). Never place inline wordmark text beside the logo image.
* **Badges:** Use a standardized right-aligned color badge to indicate the type of document (e.g. `INCIDENT REPORT` in `#4285F4`, `SRS` in `#673AB7`, `WORK UPDATE` in `#34A853`).
* **Metadata Grid:** Standardize metadata cards (Employee, Jurisdiction, Date, Status, etc.) in a grey container background (`#f8f9fa`) with thin borders (`#dadce0`) and rounded corners (`6px`).
* **Typography Hierarchy:**
  * Titles and Headings: `Roboto` (bold, geometric, clean).
  * Body, Descriptions, and Lists: `Roboto Serif` (serif, elegant, readable).
* **Section Dividers:** Separate major document sections with a horizontal line (`<hr>` or `---`) styled using brand blue (`#4285F4`) or grey (`#dadce0`).
* **Highlight Color Coding:**
  * **Success / Action Completed:** Green (`#34A853`).
  * **Warning / Incident / High Priority:** Red (`#EA4335`).
  * **Pending / Medium Priority:** Yellow (`#FBBC05`) or Purple (`#673AB7`).

### B6. Legal Entity vs. Brand Wordmark Invariants
* **Header / Wordmark / Narrative**: Never include "LLP" in the page header, title block, or general marketing narrative (use `OmmNoMi Automation` or `Next-Gen Operational Ecosystems`).
* **Footer**: Every document and page footer MUST include the legal registered entity name: **`OmmNoMi Automation LLP`** (e.g. `Mahunag · Karsog · Mandi, HP, India · OmmNoMi Automation LLP`).
* **Logo Lockup**: Always prefer the official transparent logo lockup PNG over raw CSS text hacks for executive deliverables.

### B7. Section Integrity & Anti-Cramming Protocol ("No Half-Half")
* **Zero Topic Splitting**: Never allow a section, table, matrix, or signature block to break across page boundaries. If a topic begins on a page, it must conclude on that exact same page. Expand page count rather than splitting or cramming.
* **Anti-Cramming ("No Chipku-Chipku")**: Maintain professional breathing room (minimum 10.5px font size for body text, 12–15px padding on cards, and 12–16px margins between sections).
* **Zero Orphan Word Drops**: Never allow solitary words in labels or headers to drop to a new line (e.g., "Total Engineering Scope" must never wrap "Scope" onto a line alone). Use `white-space: nowrap;` on title/metric containers.
* **Engineering Leads Formatting**: When displaying the two technical leads in metadata, format as:
  - Top line: `Nomeshwer Sharma` (linked to `https://ommnomi.in/associate/nomeshwer`)
  - Bottom line: `& Hardik Sharma` (linked to `https://ommnomi.in/associate/whardiksharma`, with `&` styled inline beside the name; never a lone `&` line).

### B8. Mandatory Two-Row Symmetrical Footer ("Aamne Saamne" Rule)
The final footer on all exported documents and reports MUST follow a strict 2-row center-aligned flex architecture:
* **Row 1 (Top Row)**:
  - **Left**: Official OmmNoMi Logo (`.agents/brand/ommnomi_logo.png`, height: ~23–24px).
  - **Right**: Registered Address (`Karsog, Mandi, Himachal Pradesh, India`, font-size: ~10px, weight: 500).
  - **Alignment**: `display: flex; justify-content: space-between; align-items: center; min-height: 24px;` (Logo & Address on the exact same horizontal baseline).
* **Row 2 (Bottom Row)**:
  - **Left**: Tagline (`Unlocking Business Potential Through Automation`, font-size: ~10px, italic).
  - **Right**: 7 Official Social Media Icon Circles (Website, LinkedIn, YouTube, GitHub, Instagram, X, Discord, diameter: 22px).
  - **Mandatory Official SVGs (Strictly Zero Emojis)**: Strictly **NEVER** use unicode emojis or text letters (`🌐`, `in`, `▶`, `GH`, `📸`, `𝕏`, `💬`) as placeholders. Always use the official OmmNoMi inline `<svg>` vector icons with their exact brand colors: Website (`#4285F4`), LinkedIn (`#0A66C2`), YouTube (`#FF0000`), GitHub (`#181717`), Instagram (`#E4405F`), X (`#000000`), Discord (`#5865F2`) as defined in `sop-html-reports`.
  - **Alignment**: `display: flex; justify-content: space-between; align-items: center; min-height: 24px;` (Tagline & Social Icons on the exact same horizontal baseline).
* **Hierarchy**: Left Column = Logo on top, Tagline below; Right Column = Address on top, Social Icons below.

### B9. Survey PDF Option Selection & Strict Normalized Equality Protocol
When rendering filled survey questionnaires and ballot-box options (`[☑]`/`[☐]`):
* **Zero Empty-String Match**: Filter out `None`, `NaN`, and empty strings `""` before evaluating option choices. In Python/JS, empty strings are substrings of all strings (`"" in "Yes"` is True), which erroneously checks both `Yes` and `No` on unanswered or skipped questions.
* **Strict Normalized Equality (Zero Substring / Prefix Matching)**: Always compare options using strict normalized equality (`norm_opt == s` or alphanumeric cleaned `c_opt == c_s`). Strictly **NEVER** use substring containment (`s in opt` or `opt in s`) or prefix slicing (`[:20]`) for ANY string length, short or long. Substrings cause catastrophic false positives where one option contains another (e.g., `"Maintain daily diary"` erroneously checking `"Maintain daily diary as taught by OSF/SVEP CRP"`, or `"I regularly share images..."` checking both WhatsApp and Instagram).
* **Bucket Overflow Normalization**: When application enums expand options beyond standard questionnaire buckets (e.g., `INC_440K-480K` or `INC_18K_20K`), map them directly to their parent questionnaire category (`Above Rs 4,00,001` or `Above Rs 6000`) before evaluation.
* **Annotate Skipped Dependent Questions**: When a question is conditionally skipped by survey logic (e.g. Q1 is "No", so Q2/Q3/Q4 are skipped), leave all checkboxes unchecked and explicitly annotate with the skip rationale: `(Not applicable — Respondent answered 'No' to Q1)`.

---


## AppSheet Rules

### A1. Strict SOP Adherence
Whenever there is a documented Standard Operating Procedure (SOP) in a Skill (like `appsheet-module-migration`), execute the steps in the **exact order** specified. Do not jump ahead, and do not skip verification steps.

### A2. AppSheet Configuration Protocol
When instructing the user to configure AppSheet tables, ALWAYS separate the instructions strictly into:
1. **Google Sheets Level**: Physical columns to add/delete.
2. **AppSheet Level**: Re-generation of the table structure.
3. **Column Type Level**: Explicitly detailing `Type`, `Initial Value`, and crucially, ensuring `Ref` columns are correctly configured to avoid invalid dereference errors.
4. **Virtual Column Level**: VCs must ONLY be added in the AppSheet editor, never the Google Sheet.

### A3. Tool Usage Enforcement
- **Schema questions:** Always run `parse_appdoc.py` first to extract exact column/table truth. Never guess schema structures from memory.
- **Enum / options / config values questions:** Always run `parse_appvariables.py` alongside `parse_appdoc.py`. The AppDoc HTML does NOT capture AppVariable values — both scripts are required for a complete picture of the app.
- If either export is known to lack data, proactively inform the user of this limitation immediately rather than waiting for an error.

```bash
# Complete app context — run BOTH:
python3 .agents/skills/appsheet-utilities/scripts/parse_appdoc.py <AppDoc.html> --compact
python3 .agents/skills/appsheet-utilities/scripts/parse_appvariables.py <AppVariables.csv> --json
```

### A4. Modern Editor Bulk Column Automation (Redux Protocol)
When configuring properties (such as `DisplayName`, `AppFormula`, or `InitialValue`) across dozens or hundreds of columns in the modern AppSheet Web Editor:
- **NEVER** recommend manual copy-pasting for each individual column through the Expression Assistant modal.
- **NEVER** use brittle DOM automation or virtual scrolling (`ReactVirtualized__Grid`) loops which cause input rollbacks.
- **ALWAYS** use the direct Redux dispatch pattern:
  1. Access the Redux store via `window.appStore` or React Fiber traversal from `.ExpressionControl` / `[role="grid"]`.
  2. Map column names to target attributes in `state.appTemplate.history[0].appTemplate.AppData.DataSchemas[schemaIdx].Attributes`.
  3. Construct a batch dictionary:
     `nameValueDict['AppData.DataSchemas[' + schemaIdx + '].Attributes[' + idx + '].' + propName] = formula;`
  4. Dispatch `{ type: 'SET_EDITOR_OPTIONS', nameValueDict, recordHistory: true, ignoreConstraints: false, skipNavigation: false }`.
  5. Dispatch `{ type: 'SHOW_SAVE_BUTTON', value: true }` so the user can commit changes with a single click of the native cloud Save button.
  6. Always provide the clean-up snippet to restore normal state and delete temporary references afterwards.

### A5. DevTools Console Script Protocol (Zero Truncation & Zero Syntax Errors)
When delivering JavaScript scripts to run in the browser console (DevTools F12):
- **Pure ASCII Only**: Strictly NEVER use multi-byte unicode characters or emojis (`✅`, `❌`, `🚀`, `╔═`) inside JS string literals or console logs. Multi-byte chars cause Windows clipboard corruption and `Uncaught SyntaxError: Invalid or unexpected token`. Use plain ASCII markers: `[OK]`, `[FAIL]`, `[WARN]`, `[INFO]`, `===`.
- **Dual-Delivery Protocol**: Always save the complete script to a repository file under `projects/<project>/scripts/` first. Then provide a clean, compact snippet in chat.
- **Line Length & Payload Chunking**: Keep snippets strictly bite-sized (<60 lines per chunk) to eliminate clipboard buffer truncation. Always validate scripts with `node -c <file>.js` before providing them. Wrap in `(function(){ try { ... } catch(e) { console.error(e); } })();` to guarantee self-healing execution.

### A6. Single-Child-Table Multi-Matrix Subtable Protocol (Context Auto-Fill)
When multiple matrix/table questions (e.g. Labor, Turnover, Capital, Loans) must be filled as inline child tables:
- **Zero Sheet Fragmentation**: Store ALL matrix data in **1 single Google Sheet** (`Survey_Tables`) using a `Table_Type` discriminator column. Never create separate physical sheets for each matrix question.
- **Context-Based Auto-Fill**: Auto-fill `Table_Type` using `CONTEXT("View")` formula so the enumerator never has to choose the type manually:
  `=IFS(IN("Labor", CONTEXT("View")), "Q6_Labor", IN("Turnover", CONTEXT("View")), "Q15_Turnover", ...)`
- **Narrow Slice Columns**: Configure slices (`Slice_Q6_Labor`, etc.) whose `Columns` array contains ONLY the fields relevant to that question.
- **Native Parent VCs**: Parent table uses `=REF_ROWS("Slice_Name", "Parent_ID")` with `IsAPartOf = true` cloned from native reference templates to avoid Error 400.
- **Dynamic Options**: Use `IFS([Table_Type] = "...", ...)` on `Row_Item` for contextual labels and dropdowns.

### A7. Automation Bot & DataAction Redux Protocol (C# Deserializer Compliant)
When programmatically injecting AppSheet Automation Bots, Processes, or DataActions via DevTools console:
- **Zero Guessing on C# Backend Types**: AppSheet backend deserializer strictly validates JSON against internal C# types (`Jeenee.DataTypes`). Any unknown class name or invalid property returns `Error 400: Something went wrong and your changes couldn't be saved`.
- **Add Row Action Standards**:
  - `ActionType` MUST be `"ADD_RECORD_TO"` (never `"ADD_ROW_TO_ANOTHER_TABLE"`).
  - `ActionDefinition.$type` MUST be `"Jeenee.DataTypes.DataActionAddRowTo, Jeenee.DataTypes"` (never `DataActionAddRow`).
  - Target table key MUST be `"ReferencedTable"` (never `"ReferencedTableName"`).
  - Field mapping key MUST be `"Assignments": [ { "Column": "...", "Value": "..." } ]` (never `"InputParametersUsed"`).
  - Root Action wrapper MUST NOT contain `$type`. `$type` is ONLY placed inside `ActionDefinition`.
- **Composite / Grouped Action Standards**:
  - `ActionType` MUST be `"COMPOSITE"`.
  - `ActionDefinition.$type` MUST be `"Jeenee.DataTypes.DataActionComposite, Jeenee.DataTypes"`.
  - Child actions list MUST be `"Actions": [ { "ActionName": "..." } ]`.
- **Navigation Action Standards ("App: go to another view within this app")**:
  - `ActionType` MUST be `"NAVIGATE_APP"` (NEVER `"LINK_TO"`, `"LINK"`, or `"LINKTO"`).
  - `ActionDefinition.$type` MUST be `"Jeenee.DataTypes.DataActionNavigateApp, Jeenee.DataTypes"`.
  - Target formula key in `ActionDefinition` and `ActionSettings` MUST be `"NavigateTarget": 'LINKTOFORM(...)'` (or `=LINKTOFORM(...)`).
  - **Mandatory ActionDefinition Object**: `action.ActionDefinition` MUST ALWAYS be present as an object containing `$type: "Jeenee.DataTypes.DataActionNavigateApp, Jeenee.DataTypes"`, `Prominence: "Display_Prominently"`, `NavigateTarget: ...`, `NeedsConfirmation: false`, etc., synchronized with `ActionSettings`. Omitting `ActionDefinition` causes the AppSheet Editor React UI to crash with `TypeError: Cannot read properties of undefined (reading 'Prominence')`.
  - **Top-Level Attribute Purity (Zero C# Deserializer Crashes)**: Never dispatch `Show_If`, `ShowIf`, `Editable_If`, `EditableIf` onto top-level `Attribute` in `DataSchemas`. Always use native C# properties: `IsHidden = true` and `IsReadOnly = true` to hide and lock key columns without Error 400.
- **Process Node (Step) Standards**:
  - Node running an action MUST use `"NodeType": "RUN_ACTION"` and `$type: "Jeenee.DataTypes.ProcessNodes.RunActionNode, Jeenee.DataTypes"`.
  - MUST supply mandatory backend fields: `"ExprLookup": {}`, `"InputAssignments": []`, `"OutputTableName": null`, `"Comment": null`, `"IsValid": true`, `"Visibility": "ALWAYS"`, `"DisableAutoUpdate": false`.
- **Idempotency Branch Standard**:
  - Every auto-population bot MUST use an If/Else branch (`NodeType: "IF_ELSE"`, `$type: "Jeenee.DataTypes.ProcessNodes.IfElseNode, Jeenee.DataTypes"`) with condition:
    `COUNT(SELECT(<ChildTable>[ID], [<ParentIdCol>] = [_THISROW].[ID])) = 0`
    to guarantee zero duplicate child row creations on subsequent edits.
- **Universal 4-Tier Store Discovery**:
  - Never rely on static element lookups. Always use recursive React Fiber traversal (`while(f) { f = f.return; }`) across `document.querySelectorAll('*')` to ensure store is located on newly loaded or refreshed pages.

### A8. Full-App Generation from SRS via Console Architecture
When an SRS (Software Requirement Specification) is provided, the complete AppSheet application can be generated in 3 clean, zero-error console stages:
1. **Stage 1 (Schema & Columns)**: Inject tables, physical/virtual columns, types, AppFormulas, and multilingual `=LOOKUP(...)` DisplayNames into `AppData.DataSchemas`.
2. **Stage 2 (Presentation & Views)**: Inject Form, Detail, Deck, and Table controls into `Presentation.Controls`. Synchronize both `control.ViewDefinition.ColumnOrder` array and serialized `control.Settings.ColumnOrder` string.
3. **Stage 3 (Behavior & Automation)**: Inject all atomic DataActions (`ADD_RECORD_TO`, `SET_COLUMN_VALUE`), Composite actions, AppEvents (`ADDS_ONLY`), AppProcesses (`IF_ELSE`, `RUN_ACTION`), and AppBots. Single cloud save commits the entire enterprise app in seconds.

### A9. Interactive Dashboard Dual-MIME Table Clipboard Protocol
When generating executive dashboards or analytical reports with client copy features:
- **1-Click Copy on Every Table / Indicator**: Provide a compact `Copy Table` button on every card with immediate visual feedback (`Copied!` in `#34A853` for 1.8s).
- **Dual-MIME Clipboard Engine**: Dispatch both `text/html` (clean table with borders, padding, headers) and `text/plain` (TSV with `\t` and `\n`). This guarantees cell-by-cell pasting in Google Sheets / Excel, and formatted visual tables in Docs / Word / PDF drafts.
- **Mandatory Provenance Header**: Every copied payload MUST embed metadata rows: Table Number & Title, original Google Sheet / AppSheet source column, Master Excel sheet name, and active filter scope (selected districts/blocks and sample $N$).
- **Zero Inline Quote Interpolation**: Never interpolate string literals into event handlers (`onchange="toggleDistrict(\'' + code + '\')"`); always pass `this.value` or bind event listeners to eliminate escaping syntax errors.
### A10. Antigravity Chrome Access Protocol (Nomeshwer Profile 1)
Whenever instructed to access Chrome or interact with live user browser sessions:
- **Zero Temporary Chrome Spawns**: NEVER attempt to spawn isolated temporary Chrome profiles, kill existing browsers, or prompt the user to re-enter Google credentials.
- **Dedicated User Profile**: The active authenticated profile is ALWAYS **Nomeshwer Sharma (`Profile 1` - `nomeshwer@ommnomi.in`)**.
- **Antigravity Extension Bridge**: The user's Chrome runs the **Antigravity Browser Extension** (`eeijfnjmjelapkebgockoeaadonbchdd`) in `Profile 1`.
- **Standard Access Procedure**:
  1. Open target workspace URLs (Sheets, AppSheet, Forms, Scripts) in Chrome using `--profile-directory="Profile 1"`.
  2. Open the Antigravity extension landing page (`chrome-extension://eeijfnjmjelapkebgockoeaadonbchdd/static/browserLanding.html`).
  3. Invoke or direct the `/browser` subagent (`TypeName: "browser"`), which connects directly via the Antigravity Extension WebSocket bridge to control active tabs without session interruptions.


### A11. AppSheet Bulk Creation Idempotency & Manager Dual-Ref Invariant
When designing bulk creation actions (`REF_ACTION` looping `ADD_RECORD_TO`) and line manager visibility slices:
- **2-Layer Idempotent Bulk Creation**:
  1. *Layer 1 (Source Candidate Filter)*: Always exclude existing targets at the source using `NOT(IN([ID], SELECT(...)))` so zero duplicate rows are queued or processed:
     `FILTER("Employee", AND(IN([Status], {"Confirmed", "Probation"}), [Project] = [_THISROW].[Input_Project], NOT(IN([ID], SELECT(ReviewEmployee[Employee], [Cycle] = [_THISROW].[ID])))))`
  2. *Layer 2 (Atomic Worker Condition Guard)*: Guard the target creation action with `COUNT(...) = 0` to prevent duplicate creation even if triggered directly or via automation bots:
     `AND(ISNOTBLANK([Input_Cycle]), COUNT(FILTER("ReviewEmployee", AND([Cycle] = [_THISROW].[Input_Cycle], [Employee] = [_THISROW].[ID]))) = 0)`
- **Multi-Phase Sequential Lifecycle De-duplication**:
  When evaluations or records are generated in sequential phases (e.g., Mid-Year `Cycle_Mid` vs Annual `Cycle_Annual`), the source filter must scope by `[Type]` dynamically derived from the parent record's status. This ensures previous phases do not block subsequent phases while completely preventing duplicate re-runs within the same phase.
- **Line Manager Dual-Ref Matching Invariant**:
  In schemas where `ReportingOfficer` can reference either `AppUser[ID]` or `Employee[ID]`, line manager slices and filtered navigation expressions MUST NEVER assume a single ID type. Always use the Dual-Match Invariant:
  `OR([Employee].[ReportingOfficer] = ANY(Me[ID]), [Employee].[ReportingOfficer] = ANY(Me[Employee]))`
  This guarantees 100% backward compatibility and fixes team visibility across all user account configurations.

### A12. Non-Destructive Clone-Testing Protocol (Zero Production Data Deletion)
When testing complex end-to-end workflows (such as Intake -> Client Generation -> Multi-Document Contract Compilation):
- **Zero Production Data Deletion**: Strictly NEVER delete, wipe, or overwrite existing client, employee, or transaction data to perform a test or create a "clean state".
- **Unique Test Persona Synthesis**: Always create distinct, isolated test clones with explicit test persona names (e.g. `Suite1Single SelfRegina`, `Suite4Dual SecondarySwapFirst`) that replicate the exact permutations needed.
- **Full Coverage Multi-Suite Matrix**: Design minimal orthogonal test suites (e.g. Single Self, Single Third-Party, Dual Normal, Dual COB Auto-Swap, EAP, Self-Pay, Exclusion) so that 100% of app logic is validated in a single run without altering historical records.
- **Client Handover Sanitization**: In client-facing communications, summarize the completed features and invite them to test directly. Never clutter client deliverables with internal test persona links or testing artifacts unless specifically requested.

### A13. Contractual Scope Discipline & Phase Boundary Protocol
When triaging client requests, bug reports, or feature inquiries:
- **Zero Scope Creep on Completed Deliverables**: Strictly verify against the project's original SRS / SOW before treating an inquiry as an issue. If a capability (e.g., inline file attachments on leave forms) was never in the original specification, explicitly inform the client that the current phase is 100% completed and delivered.
- **Strict Phase Deferral**: Never offer ad-hoc free development for unscoped features during maintenance. Log the requirement as a formal Change Request (CR) / enhancement and defer implementation to subsequent phases (e.g., Phase 3).
- **Guide to Existing Workflows First**: Proactively direct users to existing functional workarounds already available in the app (e.g., uploading documents under *Employee Profile > Documents*) while maintaining the scope boundary.

### A14. Physical Ledger Decoupled Sync & List Reference Invariant
When designing or debugging multi-table ledger systems (e.g., AttendanceRequest -> AttendanceDaily -> LeaveAllocation):
- **Physical Column Recalculation Rule**: Remember that physical columns (`Virtual? No`) with `AppFormula` only recalculate when that specific row is saved or touched via `LastEditOn = NOW()`.
- **Zero Client UI Sync Chaining (Anti-Timeout)**: Never bundle child row generation and multi-table ledger resynchronization into a single synchronous button on the client device. Decouple via asynchronous server automation:
  1. *Request Sync Guard*: Scheduled or trigger bots must guard with `[PendingRow] = 0` so request sync only executes after all child daily rows have physically landed.
  2. *Allocation Reactive Delta*: Ledger allocation sync must listen reactively on `[_THISROW_BEFORE].[LeaveUsed] <> [_THISROW_AFTER].[LeaveUsed]`, preventing redundant ledger recalculations.
- **List Reference Invariant**: In AppSheet Bot steps and `REF_ACTION`s, the **"List of row references"** property strictly accepts a List of keys (`LIST([Ref])`, `FILTER(...)`, `SELECT(...)`), never a boolean `Yes/No` expression. Boolean conditions belong exclusively in the Event condition or Step branch rule.

### A15. AppSheet Identity Whitelist vs. Database Profile Invariant
When managing user access, authentication, or troubleshooting "Access Denied" errors:
- **Two-Tier Authentication Reality**: Adding or activating a row in an internal application table (e.g., `AppUser`, `Users`, `Employees`) does NOT grant access to the AppSheet application.
- **Mandatory Whitelist Authorization**: The user's exact sign-in email address (or authorized workspace domain/subdomain) MUST be added to the **AppSheet Editor Users List (`Share > Users`)**.
- **Domain & Subdomain Matching**: Enterprise OAuth strictly evaluates subdomains (e.g., `user@sub.domain.com` vs `user@domain.com`). Always ensure subdomains are either explicitly added to the Users list or configured under authorized Domain Authentication.
- **USEREMAIL() Matching Invariant**: Ensure the email in the internal `AppUser` table matches the exact OAuth email logged into the browser, otherwise user profile slices (e.g. `Me` slice: `[Email] = USEREMAIL()`) return empty records.

### A16. Evaluation Governance & First-Entry Lock Protocol
When designing or supporting scoring, evaluation, or approval forms:
- **The First-Entry Lock (`ISBLANK([_THIS])`)**: Applying `Editable_If: =ISBLANK([_THIS])` permanently locks the field once saved, preventing post-facto score tampering.
- **Zero Client Backend Access**: Never grant end-users, team leads, or client managers direct AppSheet Editor or backend spreadsheet access to fix mistakes. Direct editor access introduces catastrophic risks to app schema, automations, and data integrity.
- **Governed Reset Action Protocol**: If users need the ability to correct mistakes, build a role-guarded workflow action (e.g., "Re-open / Reset Self Evaluation" visible only to Reporting Officers or System Admins) that clears the target fields through standard application logic.
---

## Learning & Evolution Rules

### L1. Autonomous SOP Self-Update Protocol (Zero Amnesia)
Whenever any task, bug fix, or edge-case is resolved:
- **Mandatory Autonomous Update**: The agent MUST NOT wait for the user to say "update the SOP". The agent must automatically identify what caused the error, determine the preventive rule, and immediately update the relevant SOP in `.agents/skills/<sop-name>/SKILL.md` or `.agents/AGENTS.md`.
- **Post-Fix Checklist**:
  1. What broke? (Root cause, e.g., clipboard truncation, unquoted display name division, illegal default NOW() formula).
  2. What is the permanent preventive rule?
  3. Update the target SOP file and commit the learning to git / workspace memory.
- **Slash Command Integration**: Remind the user they can also invoke `/learn` at any time to explicitly commit specific patterns to the agent's long-term memory.


