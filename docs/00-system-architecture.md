# MediFlow — System Architecture

**Team:** MediNexus  
**Programme:** ATF AI Challenge  
**Document:** 00 — System Architecture  
**Version:** 1.2  
**Status:** Proposed baseline for team review  
**Date:** 24 December 2026

## 1. Project Overview

MediFlow is a standalone AI-powered prescription-processing and quotation platform designed to reduce the manual work involved in identifying requested medicines, checking availability and retrieving prices.

The MVP will use approved sample or simulated data. It will not integrate with live mPharma or Bloom systems.

**Goal:** Work towards generating straightforward availability-and-pricing responses within two minutes. This target must be verified through testing.

## 2. Main Objectives

MediFlow will:

1. Accept prescription images or supported documents.
2. Extract text using OCR.
3. Use Google Gemini to interpret prescription information.
4. Identify unclear or uncertain information for staff review.
5. Match confirmed medicine details against a local catalogue.
6. Retrieve inventory and pricing information.
7. Generate itemized quotations.
8. Require authorized staff to verify quotations before patients receive them.
9. Maintain records of important system activities.

MediFlow supports administrative processing. It does not diagnose, prescribe, recommend treatment or independently authorize dispensing.

## 3. User Roles

| Role | Responsibilities |
|---|---|
| Patient | Submit prescriptions, track requests and view verified quotations. |
| Authorized Staff | Review uncertain information, confirm medicine matches and verify quotations. |
| Administrator | Manage staff accounts, medicine catalogue, inventory, pricing and system records. |

Access will be controlled through role-based permissions.

## 4. System Architecture

```mermaid
flowchart TD
    P[Patient Interface] --> API[FastAPI Backend]
    S[Staff Dashboard] --> API
    A[Admin Dashboard] --> API

    API --> AUTH[Authentication and Authorization]
    API --> FILES[Secure File Storage]
    FILES --> OCR[OCR Processing]
    OCR --> AI[Gemini AI]

    AI --> VAL[Backend Validation]
    VAL -->|Clear information| MATCH[Medicine Catalogue]
    VAL -->|Uncertain information| REVIEW[Staff Review]

    REVIEW --> MATCH
    MATCH --> INV[Inventory Lookup]
    INV --> PRICE[Pricing Lookup]
    PRICE --> QUOTE[Quotation Generation]
    QUOTE --> VERIFY[Staff Verification]

    VERIFY -->|Approved| PATIENT[Patient Quotation]
    VERIFY -->|Correction| REVIEW

    API --> DB[(Supabase PostgreSQL)]
    FILES --> STORAGE[(Supabase Storage)]
