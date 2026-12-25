
## 2. `docs/01-functional-requirements.md`

```markdown
# MediFlow – Functional Requirements

**Team:** MediNexus  
**Document:** 01 – Functional Requirements  
**Version:** 2.0

## 1. Authentication

- Users can register, log in and log out.
- Access is controlled by user roles.
- Users can only access authorized information.

## 2. Prescription Upload

- Patients can upload supported prescription images and documents.
- Files are validated and securely stored.
- Original documents are preserved for staff verification.

## 3. Dual-Engine Processing

- OCR independently extracts prescription text.
- Gemini independently interprets the original document.
- Both outputs are converted into a common structured format.
- The system compares medicine names and other required fields.

## 4. Agreement Processing

When both engines agree and validation succeeds:

- Use the agreed information for catalogue matching.
- Retrieve inventory and pricing.
- Generate a draft quotation for staff verification.

## 5. Disagreement Processing

When the engines disagree or information is uncertain:

- Preserve both interpretations.
- Process each interpretation separately.
- Retrieve possible catalogue matches, inventory and pricing.
- Display both results alongside the original document.
- Send the case to the staff review queue.

## 6. Medicine Matching

- Match candidate medicine information against the catalogue.
- Identify possible spelling variations.
- Flag missing, ambiguous or multiple matches.
- Never automatically confirm an uncertain medicine name.

## 7. Staff Review

- Staff can compare both readings with the original prescription.
- Staff can select or correct the appropriate information.
- Staff can resolve catalogue matching uncertainties.
- Staff must verify the final quotation before patient access.

## 8. Inventory and Pricing

- Retrieve availability from inventory records.
- Retrieve prices from pricing records.
- Clearly identify unavailable products and missing prices.
- Preserve the item and price details used in previous quotations.

## 9. Patient Access

- Patients can track prescription request status.
- Patients can view verified quotations.
- Patients cannot access another patient's records.

## 10. Administration

- Administrators can manage authorized staff accounts.
- Administrators can manage catalogue records, inventory and pricing.
- Important administrative actions are recorded.

## 11. Acceptance Criteria

The MVP must demonstrate that:

1. Users can authenticate and access authorized features.
2. Patients can upload supported prescriptions.
3. OCR and Gemini independently process the same document.
4. The system compares their medicine-name readings and other fields.
5. Agreed results proceed through catalogue, inventory and pricing checks.
6. Disagreements produce two separate candidate-processing results.
7. Staff can compare, select or correct the information.
8. Staff can verify and release quotations.
9. Patients can view their verified quotations.
10. Errors and unauthorized access are handled safely.

## 12. Scope Limitations

- The MVP uses approved sample or synthetic data.
- No live mPharma or Bloom integration.
- MediFlow does not independently prescribe, diagnose or authorize dispensing.
