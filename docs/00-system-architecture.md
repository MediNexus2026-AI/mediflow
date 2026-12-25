# MediFlow – System Architecture

**Team:** MediNexus  
**Programme:** ATF AI Challenge  
**Status:** Proposed implementation architecture

## 1. Project Overview

MediFlow is a standalone prescription-processing and quotation platform. It uses OCR and Google Gemini to independently interpret prescription documents, compare results, check medicine catalogue records, inventory and pricing, and prepare quotations for staff verification.

## 2. Technology Stack

- **Frontend:** Next.js, TypeScript and Tailwind CSS.
- **Backend:** Python and FastAPI.
- **Database:** Supabase PostgreSQL.
- **Authentication:** Supabase Auth.
- **File Storage:** Supabase Storage.
- **OCR:** Replaceable OCR engine.
- **AI:** Google Gemini API.
- **Hosting:** Vercel for frontend and a Python-compatible backend host.

OCR and Gemini will only be accessed through the backend. API keys must never be exposed in the frontend.

## 3. System Architecture Diagram

```mermaid
flowchart TD
    A[Patient uploads prescription] --> B[Backend validates and stores original file]

    B --> C[OCR independently reads document]
    B --> D[Gemini independently interprets original document]

    C --> E[Structured OCR result]
    D --> F[Structured Gemini result]

    E --> G[Comparison Engine]
    F --> G

    G --> H{Do results agree and pass validation?}

    H -->|Yes| I[Use agreed information]
    I --> J[Medicine catalogue matching]
    J --> K[Inventory and pricing]
    K --> L[Draft quotation]

    H -->|No| M[Preserve both interpretations]
    M --> N[Process OCR interpretation separately]
    M --> O[Process Gemini interpretation separately]

    N --> P[Possible catalogue matches]
    O --> Q[Possible catalogue matches]

    P --> R[Retrieve inventory and pricing]
    Q --> S[Retrieve inventory and pricing]

    R --> T[Staff review dashboard]
    S --> T
    L --> T

    T --> U[Compare results with original prescription]
    U --> V[Staff selects or corrects information]
    V --> W[Final quotation]
    W --> X[Authorized staff verification]
    X --> Y[Patient views verified quotation]
