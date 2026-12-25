# MediFlow – Functional Requirements

**Project:** MediFlow  
**Team:** MediNexus  
**Stage:** 01 – Functional Requirements

## 1. Purpose
MediFlow will simplify prescription processing by extracting medicine information, checking catalogue availability and pricing, and generating quotations for staff verification.

## 2. User Roles

- **Patient:** Creates an account, uploads prescriptions and views quotation status and verified quotations.
- **Pharmacy Staff:** Reviews uncertain information, confirms medicine matches and verifies quotations.
- **Administrator:** Manages staff accounts, medicine catalogue, inventory, pricing and system settings.

## 3. Core Functional Requirements

### 3.1 Authentication
- Users must be able to register, log in and log out.
- Access must depend on assigned user roles.
- Users must only access information they are authorized to view.

### 3.2 Prescription Upload
- Patients must be able to upload prescription images or supported documents.
- The system must validate file type and size.
- Uploaded files must be stored securely.

### 3.3 OCR and AI Processing
- OCR must extract visible text from uploaded prescriptions.
- Gemini must interpret the extracted information and identify medicine details.
- The system must detect missing, unclear or uncertain information.
- Uncertain results must be sent for authorized staff review.
- The AI must not invent missing information.

### 3.4 Medicine Matching
- Extracted medicine information must be matched against the MediFlow medicine catalogue.
- Uncertain or multiple possible matches must be flagged for staff review.

### 3.5 Inventory and Pricing
- The system must check medicine availability using its inventory records.
- It must retrieve prices from its pricing records.
- Unavailable items and missing prices must be clearly identified.

### 3.6 Staff Review and Quotation
- Authorized staff must be able to review uncertain prescription information and medicine matches.
- Staff must be able to correct or confirm information.
- The system must generate an itemized quotation.
- Staff must verify the quotation before it is sent to the patient.
- Previous quotations must retain the prices and item details used when they were created.

### 3.7 Patient Quotation Access
- Patients must be able to view their prescription processing status.
- Patients must be able to view quotations verified by pharmacy staff.

### 3.8 Administration
- Administrators must be able to manage medicine catalogue records.
- Administrators must be able to update inventory and pricing.
- Administrators must be able to manage authorized staff accounts.

## 4. Security and Error Handling

- Patient records and uploaded files must be protected from unauthorized access.
- API keys and sensitive credentials must remain on the backend.
- Invalid uploads and processing failures must produce clear error messages.
- Failed or uncertain AI results must not automatically become confirmed quotations.
- Important staff actions must be recorded for accountability.

## 5. Acceptance Criteria

The MVP will be considered functionally complete when:

1. Users can register, log in and access features according to their roles.
2. Patients can upload supported prescription files.
3. OCR and Gemini can process test prescriptions and return structured information.
4. Uncertain results are correctly flagged for staff review.
5. Medicine information can be matched against the catalogue.
6. Inventory and pricing information can be retrieved.
7. The system can generate itemized quotations.
8. Staff can review and verify quotations.
9. Patients can view their verified quotations.
10. Unauthorized access and major processing failures are handled safely.

## 6. Scope Limitations

- The MVP will operate independently using approved sample or synthetic data.
- No direct integration with live mPharma or Bloom systems is included.
- MediFlow will support administrative prescription processing and quotation generation, not independent clinical decisions or dispensing approval.