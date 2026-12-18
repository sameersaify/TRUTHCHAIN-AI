<div align="center">

# 🔷 TRUTHCHAIN AI

### AI-Powered Media Detection & Blockchain Verification Platform

<p>
  Detect AI-generated media. Verify digital authenticity.
  <br>
  Secure verification records with blockchain technology.
</p>

<br>

<img src="docs/images/truthchain-dashboard.webp"
     alt="TRUTHCHAIN AI Dashboard"
     width="100%"
     style="border-radius: 12px;">

<br><br>

<p>
  <img src="https://img.shields.io/badge/Next.js-14.2.15-black?style=for-the-badge&logo=next.js" alt="Next.js">
  <img src="https://img.shields.io/badge/React-TypeScript-blue?style=for-the-badge&logo=react" alt="React">
  <img src="https://img.shields.io/badge/Python-FastAPI-009688?style=for-the-badge&logo=fastapi" alt="FastAPI">
  <img src="https://img.shields.io/badge/ONNX-Runtime-005CED?style=for-the-badge" alt="ONNX Runtime">
</p>

<p>
  <img src="https://img.shields.io/badge/Blockchain-Polygon_Amoy-8247E5?style=for-the-badge&logo=polygon" alt="Polygon">
  <img src="https://img.shields.io/badge/Authentication-Supabase-3ECF8E?style=for-the-badge&logo=supabase" alt="Supabase">
  <img src="https://img.shields.io/badge/Deployment-Vercel-black?style=for-the-badge&logo=vercel" alt="Vercel">
  <img src="https://img.shields.io/badge/Backend-Render-46E3B7?style=for-the-badge&logo=render" alt="Render">
</p>

<br>

[Live Demo](https://truthchain-ai.vercel.app/) •
[Report a Bug](https://github.com/sameersaify/TRUTHCHAIN-AI/issues) •
[Request a Feature](https://github.com/sameersaify/TRUTHCHAIN-AI/issues)

</div>

---

## 🌐 About The Project

**TRUTHCHAIN AI** is an AI-powered digital media verification platform designed to help identify potentially AI-generated or manipulated media.

It combines machine-learning-based detection with blockchain technology to create a transparent and verifiable record of analysis results.

The platform aims to address the growing challenge of digital misinformation by combining AI detection, cryptographic fingerprinting, and decentralized verification.

### 🎯 Our Mission

To make digital content more transparent, trustworthy, and verifiable through the power of Artificial Intelligence and Blockchain.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🤖 AI Detection | Analyze supported media using an AI detection model. |
| 📊 Detection Score | View model-generated scores and analysis results. |
| 🔐 Digital Fingerprinting | Generate SHA-256 fingerprints for files and reports. |
| ⛓️ Blockchain Registry | Register verification records on Polygon Amoy. |
| 🔎 Certificate Verification | Verify registered records using certificate IDs. |
| 👤 User Authentication | Secure email authentication using Supabase. |
| 📁 Scan History | Access previously generated analysis results. |
| 🛡️ Admin Dashboard | Dedicated administration interface. |

---

## ⚙️ How It Works

<div align="center">

| Step | Process | Description |
|:---:|---|---|
| 01 | 📤 Upload | Upload a supported image. |
| 02 | 🧠 Analyze | The detection model analyzes the uploaded media. |
| 03 | 🔐 Fingerprint | Generate SHA-256 hashes for the file and report. |
| 04 | ⛓️ Register | Register the hashes on the Polygon Amoy blockchain, when selected. |
| 05 | 🔎 Verify | Verify the registered information using its certificate ID. |

</div>

---

## 🛠️ Technology Stack

### Frontend
- Next.js 14
- React
- TypeScript
- Tailwind CSS

### Backend & AI
- Python
- FastAPI
- ONNX Runtime
- CommunityForensics DeepfakeDet-ViT INT8

### Blockchain
- Solidity
- Hardhat
- Polygon Amoy Testnet

### Authentication & Deployment
- Supabase Authentication
- Vercel
- Render

---

## 🏗️ System Architecture

```text
              USER
               |
               ▼
       NEXT.JS FRONTEND
               |
               ▼
          FASTAPI
           BACKEND
               |
       ┌───────┴────────┐
       ▼                ▼
  AI DETECTION      SHA-256 HASH
  ONNX MODEL             |
       |                 ▼
       |           POLYGON AMOY
       |           SMART CONTRACT
       |                 |
       └────────┬────────┘
                ▼
          SCAN RESULTS
                |
                ▼
        CERTIFICATE VERIFY
