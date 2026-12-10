# 🦀 Microsoft-DeepBlue-SecOps

> **Deep-dive Threat Hunting, Detection Engineering & SOC Automation for the Microsoft Security Ecosystem.**

Welcome to **Microsoft-DeepBlue-SecOps**—an open-source repository built for Blue Teams, SOC Analysts, and Security Engineers working with **Microsoft Defender XDR**, **Microsoft Sentinel**, and **Azure Security**. 

Here you will find battle-tested KQL hunting queries, analytic rules, and Python automation templates to turn threat intelligence into actionable defense.

---

## 🗂️ Repository Structure

* **[`Hunting-Queries/`](./Hunting-Queries)** – Proactive KQL threat hunting queries for Microsoft Defender XDR and Sentinel (mapped to MITRE ATT&CK and emerging CVEs).
* **[`Analytic-Rules/`](./Analytic-Rules)** – Production-ready detection rules (KQL & YAML templates) for Defender XDR Custom Detections and Microsoft Sentinel.
* **[`Automation/`](./Automation)** – Python templates and API scripts (Microsoft Graph Security API, Defender API) for alert enrichment and automated incident response.

---

## 🔍 Latest Detections & Hunting Packs

| Date | Category | Name / CVE | Description | Link |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-10 | Vulnerability Hunting | **CVE-2026-142748 (NemesIIS)** | KQL queries to detect `w3wp.exe` child/grandchild anomalies, baseline deviations, and `vbc.exe` web shell compilation. | [View Pack](./Hunting-Queries/Vulnerability-Hunting/CVE-2026-142748-NemesIIS) |

---

## 🛠️ How to Use
1. **Hunting Queries (`.kql`):** Copy the query into **Microsoft Defender XDR → Hunting → Advanced hunting** (or Sentinel Logs), adjust the `Lookback` timeframe to your needs, and validate results before creating custom detection rules.
2. **Analytic Rules:** Review entity mappings and exclusions (`False Positives` section in each folder's README) before enabling automated alerting.
3. **Python Automation:** Check the respective `requirements.txt` and configure least-privilege Entra ID App Registrations for API authentication.

---

## 🤝 Contributing & Feedback
Found a false positive, have an idea for optimization, or want to share a detection rule? Feel free to open an **Issue**, submit a **Pull Request**, or connect with me on [LinkedIn](https://www.linkedin.com/in/DEIN-PROFIL)!

## ⚠️ Disclaimer
*This is an independent community project and is not affiliated with, endorsed, or sponsored by Microsoft Corporation. Always validate and tune queries and scripts in a test environment before deploying them to production.*
