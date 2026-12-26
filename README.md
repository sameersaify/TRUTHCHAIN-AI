<div align="center">

# TRUTHCHAIN AI

### AI-Powered Media Detection & Blockchain Verification

**Analyze digital media. Generate cryptographic fingerprints. Preserve verifiable records.**

<p>
  <a href="https://truthchain-ai.vercel.app/"><strong>Live Application</strong></a>
  ·
  <a href="https://github.com/sameersaify/TRUTHCHAIN-AI"><strong>GitHub Repository</strong></a>
  ·
  <a href="https://github.com/sameersaify/TRUTHCHAIN-AI/issues"><strong>Report an Issue</strong></a>
</p>

<img src="docs/images/truthchain-dashboard.webp.png" alt="TRUTHCHAIN AI dashboard" width="100%">

<br>

![Next.js](https://img.shields.io/badge/Next.js-14.2.15-000000?style=for-the-badge&logo=next.js)
![TypeScript](https://img.shields.io/badge/TypeScript-Frontend-3178C6?style=for-the-badge&logo=typescript)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi)
![Smaug](https://img.shields.io/badge/AI_Model-Smaug_GGUF-6C5CE7?style=for-the-badge)
![Modal](https://img.shields.io/badge/Inference-Modal-FFFFFF?style=for-the-badge&logo=modal&logoColor=000000)
![Polygon](https://img.shields.io/badge/Blockchain-Polygon_Amoy-8247E5?style=for-the-badge&logo=polygon)
![Supabase](https://img.shields.io/badge/Auth-Supabase-3ECF8E?style=for-the-badge&logo=supabase)

</div>

---

## Overview

**TRUTHCHAIN AI** is a media-analysis and verification platform that combines AI-based image detection with cryptographic fingerprinting and blockchain-backed record registration.

A user uploads an image for analysis. The backend sends the image to the separately hosted **Smaug AI Image Detector** inference service. The returned model score is included in a scan report, while SHA-256 fingerprints provide identifiers for the uploaded file and report. The platform can register verification records on the **Polygon Amoy test network**.

The goal is to make media-analysis records easier to inspect and verify—not to claim that an AI detector can establish authorship with certainty.

## Live deployment

| Component | Deployment |
|---|---|
| Web application | [truthchain-ai.vercel.app](https://truthchain-ai.vercel.app/) |
| FastAPI backend | [truthchain-ai.onrender.com](https://truthchain-ai.onrender.com/) |
| Backend health check | [API `/health`](https://truthchain-ai.onrender.com/health) |
| API documentation | [Swagger UI `/docs`](https://truthchain-ai.onrender.com/docs) |
| AI inference | Modal-hosted Smaug service |
| Blockchain network | Polygon Amoy testnet |

> The inference service is accessed by the backend using server-side credentials. Keep those credentials in deployment secrets; never expose them in frontend code, source control, screenshots, or public documentation.

## Key features

| Feature | Description |
|---|---|
| **AI image analysis** | Analyze uploaded images using the Smaug AI Image Detector GGUF model. |
| **Inference isolation** | Run model inference in a separate Modal service instead of loading the model into the web API process. |
| **Detection result** | Return the model's raw score and model metadata with the scan report. |
| **SHA-256 fingerprinting** | Generate a fingerprint for the exact uploaded file and a separate fingerprint for the report. |
| **Blockchain registration** | Register verification data through a smart contract on Polygon Amoy. |
| **Certificate information** | Associate scan results with a certificate identifier and blockchain transaction details. |
| **Scan history** | Review previously created scan records. |
| **Authentication and administration** | Provide Supabase-backed authentication and administrative functionality. |

## How a scan works

1. **Upload** — The user submits an image through the web application.
2. **Validate** — The FastAPI backend validates the upload and prepares the image.
3. **Infer** — The backend makes an authenticated server-to-server request to the Modal Smaug inference API.
4. **Score** — Smaug returns an AI-detection score and model response metadata.
5. **Fingerprint** — The backend calculates SHA-256 hashes for the uploaded file and the scan report.
6. **Register** — The platform registers the verification record on Polygon Amoy when blockchain registration is enabled for the scan.
7. **Verify** — The resulting certificate and transaction information can be inspected through the application and blockchain explorer.

## System architecture

```text
                         USER
                          |
                          v
                 NEXT.JS WEB APPLICATION
                    (Vercel hosting)
                          |
                          v
                  FASTAPI BACKEND
                  (Render hosting)
                    /          \
                   /            \
                  v              v
          MODAL INFERENCE      SHA-256
             SERVICE         FINGERPRINTS
                  |              |
                  v              |
          LLAMA.CPP SERVER       |
                  |              |
                  v              |
          SMAUG GGUF MODEL       |
                  |              |
                  +-------+------+
                          |
                          v
                   SCAN REPORT
                          |
                          v
                POLYGON AMOY REGISTRY
                  (Smart Contract)
                          |
                          v
              CERTIFICATE / TX DETAILS
```

### Why inference runs separately

The Smaug model is hosted in a dedicated Modal inference service. The Render API sends it an authenticated request and receives the result. This separation keeps model loading and inference resources outside the main FastAPI web service.

The backend-to-inference connection uses:

- `SMAUG_API_URL` — the private-to-application configuration value containing the inference endpoint.
- `SMAUG_API_KEY` — the server-side credential used to authenticate inference requests.

The Modal service reads its matching secret as `TRUTHCHAIN_API_KEY`. **Do not commit or publish the value of any API key.**

## Technology stack

| Layer | Technologies |
|---|---|
| Frontend | Next.js 14, React, TypeScript, Tailwind CSS |
| API | Python, FastAPI, Uvicorn |
| Image handling | Pillow, Python image preprocessing |
| AI model | Abacus.AI Smaug AI Image Detector GGUF, Q8_0 |
| Inference runtime | llama.cpp server |
| Inference hosting | Modal |
| HTTP communication | HTTPX, authenticated multipart requests |
| Authentication / data | Supabase |
| Smart contracts | Solidity, Hardhat |
| Blockchain | Polygon Amoy testnet (Chain ID `80002`) |
| Frontend hosting | Vercel |
| Backend hosting | Render |

## Detection score and limitations

The API currently reports a **raw, uncalibrated model score** in the range returned by the model. The scan report identifies this with:

- `score.label`: `uncalibrated_model_score`
- `score.calibrated`: `null`
- `model.calibration_version`: `not_independently_calibrated`
- Model: `Smaug-AI-Image-Detector-GGUF`
- Model version: `gguf-q8_0`

A raw score is **not a calibrated probability** and should not be described as a scientifically established percentage chance that an image was AI-generated. A high or low score is a model signal, not proof of authorship.

Editing, resizing, compression, screenshots, image transformations, and generators not represented in the model's evaluation data can affect reliability. Do not use a single detector score to make consequential decisions about a person or an image.

## Blockchain verification

TRUTHCHAIN AI uses the Polygon Amoy test network for registration of verification records.

| Setting | Value |
|---|---|
| Network | Polygon Amoy |
| Chain ID | `80002` |
| Registry contract | `0xe5daf2f01729854fdbE7CD48A571b8feB7842491` |
| Explorer | [PolygonScan Amoy](https://amoy.polygonscan.com/) |

A blockchain transaction can help establish that a particular record was registered and has not been silently changed after registration. It **does not prove that the AI model's prediction is correct**, that the uploaded media is authentic, or who created it.

Polygon Amoy is a test network. Its tokens and transactions should not be treated as production-mainnet assets or records.

## API endpoints

The deployed FastAPI service exposes the following documented routes:

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/health` | Backend health and configuration status |
| `POST` | `/api/v1/scans/image` | Upload and analyze an image |
| `POST` | `/api/v1/admin/login` | Admin login |
| `GET` | `/api/v1/admin/stats` | Admin statistics |
| `GET` | `/api/v1/admin/scans` | List scan records |
| `POST` | `/api/v1/admin/scans/{scan_id}/revoke` | Revoke a scan record |

Interactive API documentation is available at [`/docs`](https://truthchain-ai.onrender.com/docs).

> The image endpoint accepts a multipart form upload with a required `file` field. Authentication requirements depend on the route and the application's configured auth mode.

## Environment configuration

Configure secrets in the hosting provider's environment-variable dashboard. Use local `.env` files only for development, and keep them out of Git.

### FastAPI backend

| Variable | Purpose |
|---|---|
| `DETECTOR_MODE` | Selects the configured detector mode; production deployment is configured as `real`. |
| `SMAUG_API_URL` | URL of the Modal Smaug inference endpoint. |
| `SMAUG_API_KEY` | Secret used by the backend to authenticate with the inference API. |
| Supabase variables | Existing project-specific Supabase configuration. |
| Polygon / Web3 variables | Existing RPC, contract, and registrar configuration. |

### Modal inference service

| Variable / secret | Purpose |
|---|---|
| `TRUTHCHAIN_API_KEY` | Modal secret value used to authenticate backend inference requests. |
| Modal Volume | Stores the downloaded Smaug model and supporting files. |

Use the exact variable names expected by the application configuration. Never put secret values in this README.

## Local development

The repository contains the web application, backend, blockchain project, and Modal inference-service code.

### Prerequisites

- Git
- Node.js and npm
- Python 3.10 or a compatible version supported by the backend dependencies
- A configured Supabase project for features that require it
- Polygon Amoy RPC and contract configuration for blockchain operations
- A configured Modal account for managing the inference service

### Get the source

```bash
git clone https://github.com/sameersaify/TRUTHCHAIN-AI.git
cd TRUTHCHAIN-AI
```

### Backend setup

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment:

**Linux / macOS**
```bash
source .venv/bin/activate
```

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Configure the required environment variables, then start the API:

```bash
uvicorn main:app --reload
```

If your local entry-point module differs, use the application import path configured by the backend project.

### Frontend setup

From the repository's frontend application directory, install dependencies and run the development server using that application's package scripts:

```bash
npm install
npm run dev
```

Open the local URL printed by Next.js in the terminal.

> Keep frontend and backend environment variables separate. Only public configuration belongs in browser-exposed variables; inference API keys, blockchain private keys, and service-role credentials must remain server-side.

## Repository areas

```text
TRUTHCHAIN-AI/
├── backend/          # FastAPI application and detection integration
├── blockchain/       # Solidity contracts and Hardhat project
├── modal-smaug/      # Modal model download, inference API and test scripts
├── docs/
│   └── images/       # Project documentation images
└── README.md
```

The frontend application is maintained in the repository's Next.js project files.

## Deployment overview

| Service | Responsibility |
|---|---|
| Vercel | Hosts the Next.js frontend |
| Render | Hosts the FastAPI backend |
| Modal | Hosts the Smaug GGUF inference runtime and model volume |
| Supabase | Provides configured authentication and application data services |
| Polygon Amoy | Stores blockchain verification registrations |

For production changes, review and test code locally before deployment. Configure secrets in the relevant provider dashboard, deploy the backend and inference service independently, and verify `/health`, `/docs`, image inference, scan history, and blockchain registration after release.

## Security notes

- Never commit `.env` files, API keys, private keys, access tokens, or service-role credentials.
- Keep `SMAUG_API_KEY` on the backend only.
- Keep `TRUTHCHAIN_API_KEY` in Modal Secrets.
- Do not expose inference credentials through Next.js client-side environment variables.
- Do not publish private test images or user scan data in repository documentation.
- Rotate credentials immediately if they are accidentally exposed.

## Project status

The deployed application has been smoke-tested with the Render health endpoint and an image-analysis request routed through the Modal Smaug inference service. The frontend has also displayed a live Smaug result.

These checks demonstrate that the tested path is operational; they are not a comprehensive benchmark of detector accuracy or a substitute for independent verification of every blockchain transaction.

## Contributing

Contributions, bug reports, and feature suggestions are welcome.

1. Fork the repository.
2. Create a focused branch.
3. Make and test your changes.
4. Open a pull request with a clear description and relevant test results.

For bugs and feature requests, use [GitHub Issues](https://github.com/sameersaify/TRUTHCHAIN-AI/issues).

## License

Add the project's chosen license here before distributing or reusing the source. Until a license is added to the repository, do not assume that the code is open for unrestricted reuse.

---

<div align="center">

**TRUTHCHAIN AI**

*Making digital media analysis more transparent and verifiable.*

[Live Application](https://truthchain-ai.vercel.app/) · [GitHub](https://github.com/sameersaify/TRUTHCHAIN-AI)

</div>
