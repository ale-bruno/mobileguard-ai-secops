# MobileGuard: Automated AI-Driven AppSec & DevSecOps Pipeline 🛡️🤖

[![Platform - Android](https://shields.io)](https://android.com)
[![Language - Kotlin](https://shields.io)](https://kotlinlang.org)
[![Security - Semgrep](https://shields.io)](https://semgrep.dev)
[![Pipeline - GitHub Actions](https://shields.io)](https://github.com)

This project is a technical proof-of-concept (PoC) demonstrating a hybrid security framework that connects **On-Device Mobile Architecture**, **Custom Static Analysis (SAST)**, and **AI-Driven Cognitive Auditing** inside an automated DevSecOps pipeline aligned with the **OWASP Mobile Top 10**.

---

## 💡 The Core Concept

Traditional mobile security reliance on standard cloud-based scanners often fails to interpret complex, contextual business-logic flaws unique to mobile environments. On the other hand, routing code or highly sensitive user context to generic cloud endpoints poses data privacy challenges.

**MobileGuard** explores a split-architecture approach to showcase advanced engineering integration:
1. **Pipeline Level (DevSecOps Core):** An automated GitHub Actions workflow running via Docker that matches fast structural signatures (Semgrep) with Cloud AI Cognition to inspect Android source code.
2. **Device Level (On-Device AI Proofing):** Architectural design blueprints optimized to leverage lightweight local LLMs (like Gemma or Llama) running entirely offline on hardware, ensuring absolute data privacy.

---

## 🏗️ Architecture & Pipeline Flow

```text
       [Code Modification] 
               │
               ├──► 1. SAST Layer (Semgrep + Docker) ────► Validates syntax & exact patterns (e.g., Log.d)
               │
               └──► 2. Cognitive Layer (Python + AI) ────► Injects code into Prompt ────► Validates OWASP M1-M10
                                                                                           │
                                                                                           ▼
                                                                                [Clean JSON for Parsing]
                                                                                           │
                                               ❌ Vulnerabilities Found ───────────────────├──► sys.exit(1) -> Block Build
                                               ✅ Secure Code ─────────────────────────────└──► sys.exit(0) -> Pass Pipeline
```

---

## 📁 Repository Structure

```text
mobileguard-ai-secops/
├── .github/workflows/
│   └── devsecops-pipeline.yml   # Orchestrates GitHub Actions Runners (CI/CD)
├── app/
│   └── VulnerableActivity.kt    # Android Kotlin test file containing targeted vulnerabilities
└── security-audit/
    ├── semgrep-rules.yaml       # Custom static signatures for the Semgrep engine
    ├── security-rules.txt       # Advanced AppSec Prompt Engineering and context guardrails
    └── scanner.py               # Model-agnostic Python automation script and JSON parser
```

---

## 🛠️ Local Emulation & Testing

### 1. Run the Custom Semgrep Scanner (Docker)
To replicate the initial static signature gate locally on your machine, navigate to the root directory and execute:
```bash
docker run --rm -v "\$(pwd):/src" returntocorp/semgrep semgrep scan --config=/src/security-audit/semgrep-rules.yaml /src
```

### 2. Run the AI Cognitive Auditor
Ensure you have a valid `GEMINI_API_KEY` exported in your environment variables, then trigger the script runner:
```bash
pip install google-genai
python security-audit/scanner.py app/VulnerableActivity.kt
```

---

## 🚀 Technical Highlights & Hacking

* **Model-Agnostic Design:** The core engine (`scanner.py`) functions like an open socket. It can be re-routed to consume cloud models (**Claude**, **GPT-4o**) or open-source local models running entirely offline via **Ollama**.
* **Structured Output Guarding:** Implements strict system prompts ensuring the AI returns a raw valid JSON payload, eliminating application parse crashes.
* **Contextual Edge:** Bridges the data flow track gap (*Taint Analysis*) where legacy scanners drop critical intents and deep link vulnerabilities.

---
## 📄 License
This architecture is licensed under the MIT License.

