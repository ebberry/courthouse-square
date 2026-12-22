# The Burton Inn — lease working folder

Deal-specific lease for **The Burton Inn** (24007 Vashon Highway SW, Burton, Vashon Island, WA):
a whole-building, single-tenant **Two-Tier Value-Sharing Lease©** between The Burton Landing LLC
(Landlord) and eBerry LLC (Tenant), with an **Option to Purchase**.

> **Not public.** `netlify.toml` force-redirects `/burton-inn/*` (and `/forms/*`) away from the
> deployed site, so committing these files does not publish them.

## Workbook (current focus)

`workbook.md` → `workbook.pdf` / `workbook.docx` (`python3 tools/build_burton_workbook.py`): the
terms to agree or discuss with the Landlord, one item at a time (proposed · why · discuss ·
Landlord's view · agreed). It is safe to share with the Landlord: it holds Tenant's proposals but
no fallback positions. Once the terms are agreed, they go into `lease.md`.

## Operating budget (Exhibit D)

`operating-budget.pdf` (`python3 tools/build_burton_budget.py`), three pages for the owner:

- **Page 1:** a summary in three sections: (A) building expenses (Tier One), (B) business
  operating income and expenses, (C) the Building Owner's Tier Two rent and its return on building
  values of $800,000, $1,200,000 and $1,800,000. Columns: startup year, floor, target, optimistic.
- **Page 2:** the stabilized target year, laid out like the Courthouse Square Exhibit D Tier One
  budget sheet (summary box, boxed ledger, Shared / Inn Rooms / Food & Bev columns). Upkeep and
  utilities are split into line items, with a 10% contingency in place of a management fee or
  repair reserve.
- **Page 3:** the same lines for the startup year (kitchen and bar open for the second half
  only), a rooms-only year, the floor, the target and the optimistic case, with Tier Two rent and
  what is left.

Upkeep and utility lines are low estimates (no bills or quotes yet; the tenant does most upkeep
labor); electricity is a $15,000 placeholder that allows for the solar on the building. Kitchen and
bar labor is the greater of 32% of sales or the cost of staffing the schedule, so the weak cases do
not understate labor. All inputs sit at the top of the build script, in a `model()` shared with the prospectus
numbers. The same inputs and formulas are in the Google Sheet "Burton Inn - Exhibit D - Projected
Operating Budget" (tabs: Summary, Exhibit D, Cases, Assumptions); the PDF is built from the script, not the
sheet, so change both together.

## Prospectus

`prospectus.md` → `prospectus.pdf` (`python3 tools/build_burton_prospectus.py`): "A Five-Year Lease
and a Path to Purchase", v4.6 (December 22, 2026), five pages for the owner. It covers the five-year
path, what changed since July, the rent, who does what, what the owner receives, the capped-share
price method, the two purchase scenarios, the extension, zoning, and the revenue assumptions. It is
written as information, not a pitch.

`prospectus.md` is a **template**: names in braces (`{T_rev}`, `{sumF}`, ...) are filled in at build
time from the Exhibit D model in `tools/build_burton_budget.py`, so the two documents always agree.
To change a number, change the model inputs and rebuild both.

## Structure (one standalone lease)

`lease.md` is the whole lease: a single-tenant, whole-building lease directly between the owner and
the tenant. Draft v1.1, December 22, 2026. It keeps the Two-Tier rent structure and the owner's
standard protections from the Two-Tier form (late charges, insurance limits, liens, casualty,
default, holdover, lender and estoppel terms), and leaves out the multi-tenant parts that do not
apply (CAM charges, proportionate share, escrow and reconciliation, relocation, recapture, security
deposit, guaranty, site rules). Sections: 1 Parties and Property · 2 Term and Renewal · 3 Rent ·
4 Books and Inspection · 5 Use and Operating Standards · 6 Condition and
Repairs · 7 Insurance and Utilities · 8 Zoning, Permits, and Opening ·
9 Casualty and Condemnation · 10 Transfers, Entry, and Lenders · 11 Default and Remedies ·
12 Resolving Disputes · 13 Path to Purchase · 14 Septic, Alley, Yellow House ·
15 General; Exhibits A Legal Description · B Landlord's Work · C Tier One Budget.

The earlier three-section draft (Section 1/3 `terms-sheet.md` v0.16 on top of the shared form
`forms/two-tier-v2.1.md`) is kept in `archive/two-tier-draft/`. The shared form stays in `forms/`
for Courthouse Square leases.

## The economics

- **Tier One (operating costs, NNN):** Tenant pays taxes, Landlord's building insurance, and routine
  upkeep at actual cost (about $21,300/yr; Exhibit C), plus all utilities directly. There is no
  management fee and no escrow account.
- **Tier Two (Landlord Investment):** the greater of **$1,650/month** (from Jan 1, 2028; none in
  Lease Year 1) or **10% of Gross Revenue** for the Lease Year. The minimum is paid monthly. The
  percentage is paid quarterly by Apr 30 / Jul 31 / Oct 31 / Jan 31, with a true-up by March 31.
- **Term:** five years, signing through Dec 31, 2031. Lease Years are calendar years, except that
  Lease Year 1 runs from signing through Dec 31, 2027. Tenant may renew once for five years
  (2032-2036) with Tier Two renegotiated; the renewal is separate from the purchase option. Tenant may
  leave on Dec 31, 2029 with notice by June 30, 2029 (no fee).
- **Option to Purchase (Section 13):** price = as-is appraisal at signing, adjusted for inflation at a
  spring-2030 value review, plus half of any excess of rent-based value, capped at 10% ("capped
  share"). Tenant may include the Yellow House parcel. The appraiser states the rent-to-value rate at
  signing. The price then rises with inflation (Seattle CPI-U, 0-5% a year) until closing.

## Build

- `python3 tools/build_burton_lease.py` → `lease.pdf`. The footer version comes from the
  `**Draft v1.1 — …**` line.
- `python3 tools/build_burton_docx.py` → `lease.docx` for redlining.
- Both highlight numbers to review (yellow) and blanks to fill in (blue). The rules are in
  `tools/lease_marks.py`; `lease.md` itself has no highlight markup.

## Open before signing

- Landlord's mailing address (Section 1.1); Side Agreement date (Section 1.4) and a check of its terms;
  King County tax parcel number and full legal descriptions, inn and Yellow House (Exhibit A).
- Section 14 details: septic agreement, alley description, Yellow House operating standards.
- Zoning: Mark Rowe (King County) feedback; the B&B-as-operator-residence path; the sunroom violation.
- Title report confirming there is no mortgage (Section 10.4). Washington real estate attorney's review.
- Tom's acceptance of the 10% / $1,650 Tier Two terms.
