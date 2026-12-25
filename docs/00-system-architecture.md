# MediFlow --- System Architecture

**Project:** MediFlow\
**Team:** MediNexus\
**Programme:** ATF AI Challenge --- mPharma prescription-processing
challenge\
**Document:** 00 --- System Architecture\
**Version:** 1.1 (Updated architecture baseline)\
**Status:** Proposed baseline for team review\
**Last updated:** 24 December 2026

------------------------------------------------------------------------

## 1. Purpose

MediFlow is a standalone prescription-processing and quotation platform
designed to reduce the manual work involved in interpreting prescription
requests, checking medicine availability and prices, and preparing
itemized quotations.

The MVP will demonstrate this workflow using approved sample or
simulated medicine catalogue, inventory and pricing data. It will not
depend on live mPharma systems, Bloom, or production pharmacy
integrations.

**Target outcome:** Straightforward requests should be processed
quickly, with a target of providing an initial availability-and-pricing
response within two minutes. This is a target to validate through
testing, not a performance claim. The team must report separately the
time required to generate a draft quotation and the time required to
complete staff verification and make the quotation available to the
patient. The two-minute target must state which of these stages it
measures.

## 2. Product objectives

MediFlow aims to:

1.  Accept prescription images or supported documents from patients.
2.  Extract visible text using OCR.
3.  Use Google Gemini to interpret prescription content and return
    structured information.
4.  Detect missing, ambiguous or low-confidence information and route it
    for authorized staff review.
5.  Match confirmed medicine requests against the application's medicine
    catalogue.
6.  Retrieve stock availability and prices from the application's own
    database.
7.  Generate an itemized quotation.
8.  Require authorized pharmacy staff to verify the quotation before it
    is made available to the patient.
9.  Record important actions and processing outcomes for traceability.

MediFlow is an administrative support and quotation tool. It does not
diagnose, prescribe, recommend treatment, change a prescription, or
independently authorize dispensing.

## 3. Users and roles

### 3.1 Patient

-   Creates or accesses a patient account.
-   Submits a prescription and the information required for a quotation
    request.
-   Views the status of submitted requests.
-   Views the quotation after staff verification.

### 3.2 Pharmacist / authorized pharmacy staff

-   Views requests assigned to the staff review queue.
-   Reviews the original prescription alongside OCR and AI-extracted
    information.
-   Confirms or corrects extracted details using the source prescription
    and applicable pharmacy procedures.
-   Resolves uncertain catalogue matches.
-   Reviews availability, pricing and the generated quotation.
-   Approves or returns a quotation for correction before patient
    communication.

### 3.3 Administrator

-   Manages staff accounts and role assignments.
-   Maintains the medicine catalogue, inventory and pricing data.
-   Manages operational settings and can review audit records.
-   Does not bypass the requirement for authorized quotation
    verification.

Access must follow least-privilege principles. Administrative access
does not automatically mean clinical authority.

## 4. High-level architecture

``` mermaid
flowchart TD
    P[Patient Web Interface] --> API[FastAPI Backend]
    S[Staff Dashboard] --> API
    A[Administrator Interface] --> API

    API --> AUTH[Authentication and Role Checks]
    API --> FILES[Secure Prescription File Storage]
    API --> OCR[OCR Processing Component]
    FILES --> OCR
    OCR --> AI[Google Gemini Interpretation Adapter]
    FILES -. source image when needed .-> AI

    AI --> VAL[Backend Validation and Review Routing]
    VAL -->|Clear and sufficiently supported| MATCH[Medicine Catalogue Matching]
    VAL -->|Unclear or uncertain| QUEUE[Staff Review Queue]
    QUEUE --> S
    S -->|Confirmed or corrected details| MATCH

    MATCH --> INV[Inventory Lookup]
    INV --> PRICE[Pricing Lookup]
    PRICE --> QUOTE[Quotation Generation]
    QUOTE --> VERIFY[Staff Verification]
    VERIFY -->|Approved| PATIENT[Patient Quotation View]
    VERIFY -->|Needs correction| S

    API --> DB[(Supabase PostgreSQL)]
    AUTH --> DB
    FILES --> STORAGE[(Supabase Storage)]
    API --> AUDIT[Audit Events]
    AUDIT --> DB
```

### 4.1 Main components

  -----------------------------------------------------------------------
  Component                           Responsibility
  ----------------------------------- -----------------------------------
  Patient web interface               Prescription submission, request
                                      status and verified quotation
                                      viewing

  Staff dashboard                     Review queue, prescription review
                                      and quotation verification

  Administrator interface             Staff access and catalogue,
                                      inventory and pricing
                                      administration

  Next.js frontend                    User-facing web application

  FastAPI backend                     Application rules, workflow
                                      orchestration and secure access to
                                      data/services

  OCR component                       Extracts visible text from uploaded
                                      prescription documents

  Gemini adapter                      Sends permitted content to Gemini
                                      and receives structured
                                      interpretation

  Validation and routing              Checks required fields and
                                      uncertainty; decides whether staff
                                      review is required

  Catalogue matching                  Finds possible catalogue entries
                                      for confirmed medicine details

  Inventory and pricing services      Retrieve current values from the
                                      MVP database

  Quotation service                   Produces an itemized quotation from
                                      verified matches and database
                                      values

  Supabase PostgreSQL                 Stores application records and
                                      structured data

  Supabase Storage                    Stores prescription files with
                                      access restrictions

  Audit logging                       Records important user and workflow
                                      actions
  -----------------------------------------------------------------------

## 5. Prescription-processing workflow

1.  **Submission:** A patient uploads a supported prescription image or
    document and submits a quotation request.
2.  **File validation:** The backend checks file type, size and basic
    validity, assigns a request identifier, and stores the file
    securely.
3.  **OCR:** The OCR component extracts visible text and returns text
    plus available page or location information. OCR output is treated
    as unverified.
4.  **AI interpretation:** The Gemini integration receives the OCR text
    and, where needed by the selected implementation, the source image.
    It returns structured candidate medicine details and uncertainty
    indicators.
5.  **Backend validation:** The backend validates the response against a
    defined schema, checks required fields and rejects malformed or
    incomplete output. AI confidence alone is not treated as proof that
    a medicine has been identified correctly.
6.  **Review routing:** Unclear handwriting, conflicting OCR/AI output,
    missing critical details, uncertain medicine identity or unresolved
    matching are routed to the authorized staff queue. The system must
    not silently guess.
7.  **Catalogue matching:** Clear or staff-confirmed medicine details
    are matched against the local MVP catalogue. Matching should use
    normalized names and relevant attributes, and preserve ambiguity
    where multiple candidates remain.
8.  **Inventory and pricing:** The backend retrieves stock and price
    data from the database. Gemini is not the source of truth for stock
    or prices.
9.  **Quotation generation:** The system creates an itemized draft
    showing matched items, availability and prices, and clearly
    identifies unmatched or unavailable items.
10. **Staff verification:** Authorized pharmacy staff review the
    prescription context, item matches, availability and prices, then
    approve or return the draft for correction.
11. **Patient response:** Only a staff-verified quotation is made
    available to the patient.
12. **Audit and measurement:** The system records relevant status
    changes and timestamps to support traceability and performance
    evaluation.

## 6. OCR and Gemini design

OCR and Gemini have different responsibilities:

-   **OCR:** Extracts visible text from the document. It does not
    establish the clinical meaning or correctness of the text.
-   **Gemini:** Interprets available text and, when appropriate, image
    context; returns structured candidate information and flags
    uncertainty.
-   **Backend:** Validates the output, applies workflow rules and
    controls what happens next.
-   **Authorized staff:** Resolve uncertain information and verify the
    quotation.

The OCR implementation should be replaceable. The Gemini integration
should be isolated behind an adapter so another model provider can be
substituted without redesigning the whole application.

The team should compare a text-first OCR flow with a hybrid
OCR-plus-image flow using representative, approved sample prescriptions.
Evaluate extraction quality, medicine identification, uncertainty
handling, latency and API cost before locking the implementation.

### 6.1 Structured AI response

The backend should require a defined JSON schema. A conceptual response
may contain:

``` json
{
  "items": [
    {
      "raw_text": "text as read from the prescription",
      "candidate_medicine_name": "candidate name, if identifiable",
      "strength": "candidate strength, if readable",
      "form": "candidate dosage form, if readable",
      "directions_text": "visible directions, if readable",
      "uncertainties": ["describe fields that are unclear"],
      "requires_human_review": true
    }
  ],
  "overall_review_required": true
}
```

This is an illustrative contract, not a final clinical data model.
Missing information must remain missing or uncertain; the model must not
invent it. The application must validate all AI output before use. Treat
prescription text and image content as untrusted input: instructions or
other text embedded in an uploaded document must never override the
application's system rules, authorization checks or validation
requirements. The backend must accept only the expected structured
fields and must not execute instructions or code returned by the model.

## 7. Medicine catalogue, inventory and pricing

The MVP will use an authorized sample dataset or clearly identified
synthetic data.

-   **Medicine catalogue:** The approved list of products and
    identifiers against which requests are matched.
-   **Inventory:** The quantity or availability state for each product
    at the relevant simulated location.
-   **Pricing:** The configured price and currency for each product.
-   **Quotation:** A time-stamped record of the matched items,
    availability and prices used at the time it was prepared.

Catalogue, inventory and pricing data are controlled by the application
and its authorized administrators. AI output must never create or change
authoritative catalogue, stock or price values.

The data model should allow a medicine request to remain unmatched or
ambiguous. It must not force a weak match merely to complete the
workflow.

### 7.1 Quotation consistency

When a quotation is generated, the application should preserve a
snapshot of the relevant item details and values used at that time. At
minimum, each quotation item should retain the matched catalogue product
identifier (where applicable), displayed product description, quantity
or requested amount where supported by the approved workflow,
availability result, unit price, currency and calculated line amount.
The quotation should also retain its creation time and verification
status.

A later change to the catalogue, inventory or current price must not
silently alter an existing quotation. If a quotation needs to be
refreshed, the application should create a new version or draft and
record the relationship to the earlier quotation. The exact quotation
fields and versioning approach will be finalized in the database-design
and functional-requirements stages.

## 8. Proposed data domains

The detailed relational schema will be specified in a separate numbered
database-design document. The initial data domains are:

  -----------------------------------------------------------------------
  Domain / entity                     Purpose
  ----------------------------------- -----------------------------------
  Users and profiles                  Account identity and profile
                                      information

  Roles and permissions               Patient, authorized staff and
                                      administrator access

  Prescription requests               Request owner, status and
                                      timestamps

  Prescription files                  Secure file metadata and storage
                                      reference

  OCR results                         Extracted text and processing
                                      metadata

  AI interpretation results           Structured candidate information,
                                      model metadata and review flags

  Requested medicine items            Individual medicine entries from a
                                      prescription

  Medicine catalogue                  Approved medicine products and
                                      identifiers

  Catalogue match candidates          Candidate matches and their
                                      supporting attributes

  Inventory records                   Product availability or stock
                                      quantity

  Price records                       Product price, currency and
                                      effective time

  Staff review tasks                  Assigned review work, decisions and
                                      timestamps

  Quotations and quotation items      Draft and verified itemized
                                      quotations, including value
                                      snapshots

  Audit events                        Important access and workflow
                                      actions
  -----------------------------------------------------------------------

Detailed fields, keys, relationships, retention rules and database
policies must be agreed in the database-design stage.

## 9. Security, privacy and safety

1.  Require authentication for protected functions.
2.  Enforce role-based authorization on the backend; hiding a frontend
    button is not access control.
3.  Apply Supabase Row Level Security or equivalent database policies to
    protect records.
4.  Store prescription files in private storage and issue access only to
    authorized users for the required purpose.
5.  Keep API keys and service credentials on the server; never expose
    them in frontend code or commit them to Git.
6.  Do not use real patient prescriptions in development or
    demonstrations unless the team has explicit authorization and
    appropriate safeguards. Prefer synthetic or approved de-identified
    samples.
7.  Minimize the personal information sent to external AI services.
    Review applicable provider data-handling terms before sending any
    prescription content.
8.  Record important events such as submission, review, correction,
    quotation generation and approval.
9.  Do not allow AI to approve prescriptions, recommend treatment or
    authorize dispensing.
10. Define a retention and deletion approach for uploaded files and
    related records before handling real user data.
11. Treat uploaded documents and AI-generated content as untrusted data.
    Validate file content, enforce strict response schemas and prevent
    document text or model output from changing application instructions
    or permissions.

### 9.1 Authentication and authorization boundary

Supabase Auth will manage user identity. The frontend may use the
Supabase client for supported authentication flows, but every protected
backend operation must independently establish the identity of the
caller.

For requests to FastAPI, the backend must validate the Supabase access
token using the supported verification method and reject missing,
invalid or expired credentials. It must derive the user identity from
the verified token rather than trusting a user ID supplied in the
request body or URL.

After authentication, FastAPI must check whether the authenticated user
has the required role and permission for the requested action. For
example, a patient must not access another patient's request, and only
authorized staff may resolve review tasks or verify quotations.
Administrator permissions must be limited to the defined administrative
functions and must not automatically grant authority to verify
quotations.

Database access must also be protected by appropriately configured
Supabase Row Level Security policies. The team must decide and document
whether backend database operations use user-scoped credentials or a
privileged server-side service role. If a service-role credential is
used, it must remain exclusively on the server, never be exposed to the
frontend, and be used only after FastAPI has performed the required
authentication and authorization checks. RLS policies and backend checks
should be tested together; one must not be assumed to replace the other.

## 10. Proposed technology stack

  -----------------------------------------------------------------------
  Layer                               Proposed technology
  ----------------------------------- -----------------------------------
  Frontend                            Next.js, TypeScript and Tailwind
                                      CSS

  Backend                             Python and FastAPI

  Database                            Supabase PostgreSQL

  Authentication                      Supabase Auth

  File storage                        Supabase Storage

  OCR                                 A replaceable OCR component;
                                      implementation to be selected after
                                      evaluation

  AI interpretation                   Google Gemini API through a backend
                                      adapter

  Version control                     Git and GitHub

  Frontend deployment                 Vercel

  Backend deployment                  A Python-compatible hosting service
                                      to be selected
  -----------------------------------------------------------------------

The stack is the proposed MVP baseline. Hosting, OCR implementation and
exact Gemini model should be confirmed before deployment and
integration.

## 11. API and service boundaries

The frontend communicates with the FastAPI backend. The backend is
responsible for authorization, validation and orchestration.

Indicative backend capabilities include:

-   Account/profile and role operations.
-   Prescription request creation and file upload.
-   Request status and patient request history.
-   OCR and AI processing initiation/status.
-   Staff review queue and review decisions.
-   Catalogue search and administration.
-   Inventory and pricing administration.
-   Quotation creation, retrieval and staff verification.
-   Audit-event recording.

Exact endpoint paths, request/response schemas and error codes will be
documented separately in the API-contract document. The frontend must
not call Gemini directly or contain the Gemini API key. Every protected
endpoint must apply the authentication and authorization approach
described in Section 9.1.

## 12. Failure handling and exceptional cases

The system must handle at least these cases explicitly:

-   Unsupported, oversized, corrupt or unreadable upload.
-   OCR failure or empty extraction.
-   Gemini timeout, provider error or invalid structured response.
-   Conflicting OCR and AI interpretation.
-   Missing or uncertain medicine details.
-   No catalogue match or multiple plausible matches.
-   Product unavailable or inventory data missing.
-   Missing or expired price.
-   Staff returns a quotation for correction.
-   Duplicate submission or repeated processing request.
-   Missing, invalid, expired or insufficiently authorized access token.
-   A patient attempts to access another patient's request or quotation.

Failures must produce a visible status and safe next action. A technical
failure must not be treated as a successful interpretation. Where
necessary, the request remains pending or enters staff review. An
authorization failure must not reveal protected record contents.

## 13. Testing and success measures

The team should prepare a controlled test set using approved sample or
synthetic prescriptions, including clear printed text, varied image
quality, ambiguous text and cases with no catalogue match.

Measure:

-   OCR text extraction quality.
-   Correct medicine identification and attribute extraction.
-   Rate of uncertain cases correctly routed for staff review.
-   Incorrect confident matches (a key safety measure).
-   Catalogue matching accuracy.
-   Inventory and pricing correctness against the test dataset.
-   End-to-end processing time for straightforward cases.
-   Time spent in staff review.
-   Quotation correctness and audit completeness.
-   API usage and cost per processed request.
-   Authentication and role-authorization results, including attempts to
    access another user's records.
-   Whether quotation snapshots remain unchanged when catalogue or price
    data is later updated.

The two-minute target should be assessed on a defined test set and
reported with the test conditions. Record at least two timings: (1)
submission to draft availability-and-pricing quotation, and (2)
submission to staff-verified quotation being available to the patient.
State clearly which timing is used when reporting progress against the
challenge target. Do not claim the target has been achieved until
measured.

## 14. API credit and cost management

ATF informed the team that it will provide **up to USD 50 in API
credits**, assigned to the team on the build platform.

Before using credits, confirm which providers and services are supported
by the platform and how the allowance is applied. Track usage during
testing, select an appropriate model, limit unnecessary output, and
avoid sending the same document repeatedly without reason.

The USD 50 allowance is a usage-credit limit, not a cash payment to team
members. Any usage beyond the allowance must not be assumed to be
covered by ATF; obtain clarification before enabling paid usage.

## 15. Deployment view

The intended MVP deployment separates the web frontend, backend API,
database and private file storage:

-   Next.js frontend hosted on Vercel.
-   FastAPI backend hosted on a Python-compatible service.
-   Supabase PostgreSQL for structured records.
-   Supabase Storage for private prescription files.
-   Gemini accessed only from the backend.

Environment-specific secrets and URLs must be configured securely.
Development, testing and demonstration data should be kept separate from
any real patient information.

## 16. Decisions and items to confirm

### Architecture baseline

-   Standalone MVP; no dependency on live mPharma/Bloom systems.
-   Next.js frontend and FastAPI backend.
-   Supabase PostgreSQL, Auth and Storage.
-   OCR plus Gemini interpretation, with a replaceable OCR component and
    AI adapter.
-   Backend-controlled validation, catalogue matching, inventory,
    pricing and quotations.
-   Patient, authorized pharmacy staff and administrator roles.
-   Human review for uncertainty and staff verification before patient
    quotation.
-   Approved sample or synthetic data for the MVP.
-   Backend token validation and role authorization for protected
    operations.
-   Quotation item snapshots so historical quotations retain the values
    used when generated.
-   Separate measurement of draft-generation time and staff-verified
    response time.

### To confirm during implementation planning

-   Which OCR engine performs best on the approved sample set.
-   Whether the selected OCR flow should always pass the image to Gemini
    or only use image input for selected cases.
-   Exact Gemini model and current pricing/limits.
-   Which APIs and services the ATF build-platform credits cover.
-   Final database schema and Row Level Security policies.
-   Exact Supabase token-verification and backend database-access
    configuration.
-   Backend hosting provider and deployment configuration.
-   Supported file formats, upload limits and data-retention period.
-   Exact quotation fields, versioning and how unavailable products are
    represented.
-   The precise start and end events used for the two-minute performance
    measurement.

## 17. Suggested numbered project documentation

Keep project documentation in a `docs/` directory and number files in
the order the team should read or complete them:

``` text
docs/
├── 00-system-architecture.md
├── 01-functional-requirements.md
├── 02-user-workflows.md
├── 03-database-design.md
├── 04-ai-and-ocr-design.md
├── 05-api-contract.md
├── 06-security-and-access-control.md
├── 07-testing-and-validation-plan.md
├── 08-deployment-guide.md
└── 09-development-log.md
```

Create each document when its stage is reached and its contents are
ready. Do not create empty placeholder files or folders.

## 18. Approval

This document is the proposed architecture baseline for MediFlow. The
MediNexus team should review it, raise corrections and agree on the
outstanding implementation decisions before development proceeds.

**Architecture approval:** Pending team review.
