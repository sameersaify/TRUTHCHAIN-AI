# TRUTHCHAIN AI

**AI-generated media detection with blockchain-backed verification.**

TRUTHCHAIN AI is a web application designed to help users analyze
digital images and videos for signs of AI generation or manipulation,
review scan results, and associate verification records with a
blockchain registry.

> **Project status:** Active development. Detection results are
> model-based indicators, not a guarantee of authenticity. Always
> interpret scores in context and verify important content
> independently.

------------------------------------------------------------------------

## Table of Contents

-   [Overview](#overview)
-   [Key Features](#key-features)
-   [System Architecture](#system-architecture)
-   [Technology Stack](#technology-stack)
-   [Repository Structure](#repository-structure)
-   [Getting Started](#getting-started)
-   [Environment Configuration](#environment-configuration)
-   [Running the Application](#running-the-application)
-   [Deployment](#deployment)
-   [Blockchain](#blockchain)
-   [Security Notes](#security-notes)
-   [Limitations](#limitations)
-   [Roadmap](#roadmap)
-   [Contributing](#contributing)
-   [License](#license)

------------------------------------------------------------------------

## Overview

The rapid growth of generative AI makes it increasingly difficult to
distinguish synthetic media from authentic content. TRUTHCHAIN AI brings
together machine-learning-based media analysis and blockchain-backed
record verification in one application.

The platform is organized around three components:

1.  **Media analysis** --- a user submits an image or video for analysis
    by the backend detection pipeline.
2.  **Results and history** --- the frontend presents analysis
    information and provides application pages for reviewing scans.
3.  **Verification registry** --- blockchain integration supports
    registering and checking verification records.

The project uses a Next.js frontend, a FastAPI backend, an ONNX Runtime
inference pipeline, Supabase authentication, and a Polygon Amoy
smart-contract deployment.

## Key Features

-   **AI-media analysis:** Analyze supported image and video inputs
    using the configured detection pipeline.
-   **Detection score:** Present a model-derived score to help interpret
    the analysis. It should not be treated as a calibrated probability
    unless separately validated.
-   **Scan results:** View individual scan results.
-   **Scan history:** Access the application's history interface.
-   **Blockchain-backed verification:** Connect verification records to
    the TruthChain registry deployed on Polygon Amoy.
-   **Verification pages:** Access verification workflows and
    certificate-oriented result pages.
-   **User authentication:** Supabase email authentication is used by
    the frontend when configured.
-   **Admin area:** Includes separate admin pages and backend
    admin-authentication configuration.

## System Architecture

``` text
┌─────────────────────────────┐
│       User's Browser        │
│       Next.js Frontend      │
│  Login · Dashboard · Scan   │
│  History · Verification    │
└──────────────┬──────────────┘
               │ HTTPS / API requests
               ▼
┌─────────────────────────────┐
│        FastAPI Backend      │
│  Request handling · Auth    │
│  Detection · Verification  │
└──────────────┬──────────────┘
               │
       ┌───────┴────────┐
       ▼                ▼
┌───────────────┐  ┌──────────────────┐
│ ONNX Runtime  │  │ Polygon Amoy     │
│ CPU inference │  │ TruthChain       │
│ Media model   │  │ Registry contract│
└───────────────┘  └──────────────────┘

          Supabase
     Email authentication
```

### Detection pipeline

The backend uses an ONNX Runtime CPU inference path with an INT8 model
from the CommunityForensics DeepfakeDet-ViT family. The model is loaded
from the backend's detection-model assets.

Model output is processed by the application and surfaced by the
frontend as a detection result. The output is a model score and must not
automatically be interpreted as a scientifically validated probability
of AI generation.

## Technology Stack

  Layer                Technology
  -------------------- -----------------------------------------
  Frontend             Next.js 14, React, TypeScript
  Styling              Tailwind CSS
  Backend API          Python, FastAPI
  Model inference      ONNX Runtime (CPU)
  Detection model      CommunityForensics DeepfakeDet-ViT INT8
  Authentication       Supabase Auth
  Smart contracts      Solidity, Hardhat
  Blockchain network   Polygon Amoy testnet
  Frontend hosting     Vercel
  Backend hosting      Render

## Repository Structure

The repository is organized into frontend, backend, and blockchain
components. A simplified view:

``` text
TRUTHCHAIN-AI/
├── backend/
│   ├── main.py
│   └── detection/
│       └── models/
│           └── model_int8.onnx
├── frontend/
│   ├── app/
│   │   ├── admin/
│   │   ├── dashboard/
│   │   ├── detector/
│   │   ├── history/
│   │   ├── login/
│   │   └── verify/
│   ├── components/
│   └── ...
├── blockchain/
│   ├── contracts/
│   └── ...
└── README.md
```

This is an overview rather than a complete file listing. Individual
files and scripts may differ as the project evolves.

## Getting Started

### Prerequisites

Install the following before running the project:

-   Git
-   Node.js and npm
-   Python 3
-   A Python virtual environment
-   Access to a Supabase project for email authentication
-   A Polygon Amoy RPC endpoint and funded test wallet if you intend to
    use blockchain features

The commands below assume a Linux/WSL terminal and that the repository
is cloned locally.

### 1. Clone the repository

``` bash
git clone https://github.com/sameersaersaify/TRUTHCHAIN-AI.git
cd TRUTHCHAIN-AI
```

If the repository URL above does not match your configured Git remote,
use the clone URL shown on your Git hosting page.

### 2. Set up the frontend

``` bash
cd frontend
npm install
```

Create the local environment file:

``` bash
cp .env.example .env.local
```

If the repository does not contain an `.env.example`, create
`frontend/.env.local` manually and add the variables listed in
[Environment Configuration](#environment-configuration).

Run the development server:

``` bash
npm run dev
```

The frontend is typically available at:

``` text
http://localhost:3000
```

### 3. Set up the backend

Open a second terminal:

``` bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
```

Install the backend dependencies using the dependency file present in
the backend directory. For example, if it contains `requirements.txt`:

``` bash
pip install -r requirements.txt
```

Configure the backend environment variables required by your deployment
and local configuration, then start the API:

``` bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The backend health endpoint can be checked at:

``` text
http://localhost:8000/health
```

### 4. Configure blockchain development (optional)

The blockchain component uses Hardhat and Solidity. Install its
dependencies from the blockchain project directory:

``` bash
cd blockchain
npm install
```

Use the scripts declared in `blockchain/package.json` for compiling,
testing, and deploying contracts. Keep deployment keys and RPC
credentials in environment variables; never commit them.

## Environment Configuration

Environment files should remain local and must not be committed to Git.

### Frontend

Create `frontend/.env.local` with the following variables:

``` dotenv
# FastAPI backend base URL. Do not append /health.
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000

# Supabase project configuration (public client values only).
NEXT_PUBLIC_SUPABASE_URL=https://YOUR_PROJECT_ID.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=YOUR_SUPABASE_PUBLIC_ANON_OR_PUBLISHABLE_KEY
```

For production, set `NEXT_PUBLIC_API_BASE_URL` to the deployed backend
base URL and configure the two Supabase variables in the hosting
provider's project environment settings.

**Important:** Only use the Supabase public anon/publishable key in a
`NEXT_PUBLIC_` variable. Never expose a Supabase `service_role` key or
secret key in frontend code.

### Backend

The backend requires environment configuration for the services enabled
in your deployment. Depending on the selected features, this can
include:

-   CORS allowed frontend origins
-   Admin authentication settings
-   Polygon Amoy RPC URL
-   Deployed registry contract address
-   Blockchain signer/private key or registrar configuration

Use the exact variable names expected by the backend source and
deployment configuration. Do not guess variable names, commit `.env`
files, or paste secrets into issues or chat.

## Running the Application

For local development, run the backend and frontend in separate
terminals:

**Terminal 1 --- Backend**

``` bash
cd backend
source .venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 --- Frontend**

``` bash
cd frontend
npm run dev
```

Open `http://localhost:3000` in your browser.

For a production frontend build:

``` bash
cd frontend
npm run build
```

To run the production frontend locally after building:

``` bash
npm start
```

## Deployment

The current deployment arrangement uses:

-   **Frontend:** Vercel
-   **Backend:** Render
-   **Blockchain:** Polygon Amoy testnet

### Frontend deployment checklist

1.  Import the repository into Vercel.
2.  Set the frontend project root directory to `frontend`.
3.  Configure the required frontend environment variables.
4.  Ensure the production API base URL points to the deployed backend.
5.  Deploy and confirm that the deployment status is `Ready`.

### Backend deployment checklist

1.  Create a Python web service using the `backend` directory as the
    service root.

2.  Install dependencies from the backend dependency file.

3.  Use the application start command configured for the service, for
    example:

    ``` bash
    uvicorn main:app --host 0.0.0.0 --port $PORT
    ```

4.  Add the backend environment variables through the hosting provider's
    secret/environment settings.

5.  Confirm that the `/health` endpoint returns a healthy response.

6.  Configure CORS to allow the deployed frontend origin.

### Supabase authentication checklist

1.  Add `NEXT_PUBLIC_SUPABASE_URL` and `NEXT_PUBLIC_SUPABASE_ANON_KEY`
    to the Vercel project.
2.  Apply them to the Production environment (and Preview if required).
3.  Redeploy after changing environment variables.
4.  Configure the Supabase authentication Site URL and allowed redirect
    URLs for the deployed application.
5.  Test the email sign-in flow using an account you control.

## Blockchain

TRUTHCHAIN AI integrates with a Solidity registry contract on the
Polygon Amoy testnet.

-   **Network:** Polygon Amoy
-   **Chain ID:** `80002`
-   **Registry contract:** `0xe5daf2f01729854fdbE7CD48A571b8feB7842491`

The registry is intended to provide an on-chain reference for
verification records. Blockchain registration does not prove that the
underlying media is authentic; it provides a tamper-evident record of
the registered data.

Testnet assets have no equivalent guarantee of real-world monetary
value. Confirm the active network and contract address before submitting
transactions.

## Security Notes

-   Never commit `.env`, `.env.local`, private keys, JWT secrets, admin
    passwords, or service-role credentials.
-   Keep privileged credentials on the backend only.
-   Use Supabase public anon/publishable credentials only in
    browser-exposed variables.
-   Restrict CORS to the frontend origins you actually use.
-   Validate uploaded files on the backend, including file type and
    size.
-   Treat uploaded media and model outputs as untrusted input.
-   Use HTTPS for production frontend, backend, and authentication
    redirects.
-   Rotate any credential that has been accidentally exposed.
-   Do not use development authentication settings in a public
    production deployment.

## Limitations

-   AI-media detectors can produce false positives and false negatives.
-   Detection scores depend on the model, preprocessing, input quality,
    and media characteristics.
-   A detection score is not a legal determination or proof of
    authenticity.
-   Blockchain registration proves that a record was registered, not
    that the submitted media is genuine.
-   The Polygon Amoy deployment is a testnet deployment, not a
    production-mainnet guarantee.
-   Performance and supported file formats depend on the current backend
    implementation and deployment resources.

## Roadmap

Potential areas for continued development:

-   Expand and independently evaluate the detection dataset.
-   Calibrate model scores and publish transparent evaluation metrics.
-   Improve detection support for different image and video formats.
-   Add robust upload validation, rate limiting, and abuse protection.
-   Improve scan-history filtering and result explainability.
-   Add automated backend, frontend, and smart-contract tests.
-   Strengthen production authentication, monitoring, and deployment
    checks.
-   Document API endpoints and smart-contract interfaces.

## Contributing

Contributions, bug reports, and suggestions are welcome.

1.  Fork the repository.

2.  Create a feature branch:

    ``` bash
    git checkout -b feature/your-feature-name
    ```

3.  Make focused changes and add or update tests where appropriate.

4.  Run the relevant checks, including the frontend production build.

5.  Commit your changes with a clear message.

6.  Open a pull request describing the change and its impact.

Please do not include credentials, private user data, or copyrighted
media in issues or pull requests.

## License

No license information has been specified here. Unless a license file is
added to the repository, all rights remain with the copyright holder and
reuse is not automatically granted.
