# Small Business Cyber Checkup — Ridgeline Hardware and Supply

## Project Overview
**Repository:** [FeikL2002/cyber-checkup](https://github.com/FeikL2002/cyber-checkup) (`client-version` branch)  
**Client:** Ridgeline Hardware and Supply (12-person retail store where the owner manages IT)  
**Purpose:** A Python CLI security checkup that evaluates 16 yes-or-no security habits across backups, software updates, multi-factor authentication (MFA), shared accounts, and phishing, then prioritizes the highest-impact fix first.

---

## How It Works
- **Weighted Scoring (`questions.csv`):** Each question has a category, positive whole-number point value, and plain-English fix.
- **Risk Cutoffs:**
  - **Low Risk:** 75% or higher
  - **Moderate Risk:** 50% to 74%
  - **High Risk:** Below 50%
- **Guided Q&A & Summary:** Owners can take the checkup, ask plain-English security questions (such as *"What does MFA mean?"* or *"What should I fix first?"*), and view a prioritized action plan ordered by point weight.

---

## Reflection

This tool solves a clear prioritization problem for Ridgeline Hardware and Supply: the owner handles IT alongside running a twelve-person retail store and needs a fast, plain-English way to spot critical gaps—like missing inventory backups or unverified supplier payment requests—without getting lost in technical jargon. Building and testing the 16-question checkup showed that small business owners rarely have dedicated security teams or unlimited budgets, so cybersecurity tools have to meet them where they are by turning broad frameworks into one clear, highest-impact step to tackle first.

Working on this project mirrors real-world entry-level IT and cybersecurity consulting, where success depends as much on clear communication and usability as it does on technical accuracy. Structuring weighted risk scoring in Python, validating CSV data to prevent runtime errors, and writing plain-language explanations for concepts like multi-factor authentication reinforced how security analysts translate complex standards—such as CISA's Cyber Essentials—into practical, repeatable habits that non-technical staff can actually follow.
