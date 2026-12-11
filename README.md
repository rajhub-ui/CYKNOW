![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Flask](https://img.shields.io/badge/Framework-Flask-black)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-blue)
![TailwindCSS](https://img.shields.io/badge/Styling-Tailwind_CSS-38B2AC)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🚨 The Problem
India is witnessing a massive surge in cyber fraud, with citizens losing thousands of crores to "Digital Arrest" scams, phishing links, and malicious APKs. 
Existing solutions are mostly static government portals or expensive corporate tools. There is a critical gap for an **interactive, real-time, and accessible intervention tool** that not only educates citizens but also helps them verify a threat *at the exact moment* they are being targeted.

## 📸 Platform Preview

| Landing Page | Command Center Dashboard |
| :---: | :---: |
| <img src="screenshots/home.png" width="400" alt="Home"> | <img src="screenshots/dashboard.png" width="400" alt="Dashboard"> |

| AI Scam Triage | Interactive Simulations |
| :---: | :---: |
| <img src="screenshots/triage.png" width="400" alt="Triage"> | <img src="screenshots/simulation.png" width="400" alt="Simulation"> |

## 🏗️ System Architecture
1. **Frontend**: Responsive UI built with Tailwind CSS and Vanilla JS.
2. **API Layer**: Flask routes handle authentication (JWT/Google OAuth) and rate-limiting.
3. **Core Engine**: A Hybrid Heuristic + Hugging Face AI model analyzes text for the 4 psychological pillars of a scam (Authority, Urgency, Isolation, Extraction).
4. **Database**: A cloud-hosted PostgreSQL database stores user progress, simulation scores, and anonymous analytics.

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.