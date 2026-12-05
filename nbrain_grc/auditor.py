"""Deterministic Sovereign GRC Readiness & Statutory Exposure Engine (Decimal HALF_UP)."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
from typing import Any

FRAMEWORKS: dict[str, dict[str, Any]] = {
    "NCA-ECC-2": {
        "jurisdiction": "SA",
        "authority": "Saudi National Cybersecurity Authority (NCA)",
        "title_en": "Essential Cybersecurity Controls (ECC-2:2024)",
        "title_ar": "الضوابط الأساسية للأمن السيبراني NCA ECC-2",
        "currency": "SAR",
        "controls": [
            ("ECC-1-1", "Cybersecurity Strategy & Board Charter Approved", 15),
            ("ECC-2-4", "In-Kingdom Sovereign Hosting & Cloud Encryption (KMS)", 25),
            ("ECC-2-9", "Multi-Factor Authentication (MFA) on Privileged & Remote Access", 20),
            ("ECC-2-14", "Immutable Audit Logs & 24/7 SOC SIEM Retention (>=12 Months)", 20),
            ("ECC-4-1", "Third-Party & AI Vendor Supply-Chain Attestation (SBOM/SLSA)", 20),
        ],
    },
    "SAMA-CSF": {
        "jurisdiction": "SA",
        "authority": "Saudi Central Bank (SAMA)",
        "title_en": "SAMA Cyber Security Framework (Target Maturity Level 3+)",
        "title_ar": "إطار الأمن السيبراني للبنك المركزي السعودي ساما",
        "currency": "SAR",
        "controls": [
            ("SAMA-3.1", "CISO Independence & Annual Board Cyber Reporting", 15),
            ("SAMA-3.2", "Payment & Tax Decimal Precision Integrity Controls", 20),
            ("SAMA-3.3", "In-Kingdom Financial Data Residency & HSM Key Custody", 30),
            ("SAMA-3.4", "Red-Team & Prompt-Injection Testing for AI Banking Agents", 20),
            ("SAMA-3.5", "Regulated Cloud Outsourcing Notification & Exit Plan", 15),
        ],
    },
    "ARAMCO-CCC": {
        "jurisdiction": "SA",
        "authority": "Saudi Aramco (SACS-002)",
        "title_en": "Saudi Aramco Third-Party Cybersecurity Compliance Certificate (CCC)",
        "title_ar": "شهادة امتثال الأمن السيبراني لموردي أرامكو SACS-002",
        "currency": "SAR",
        "controls": [
            ("CCC-01", "Corporate Email SPF, DKIM (2048-bit), DMARC Reject Enforcement", 25),
            ("CCC-02", "Endpoint EDR, Patching SLA (<14 Days Critical) & Disk Encryption", 25),
            ("CCC-03", "Strict Prohibition of Personal Email / Unapproved Public Cloud", 25),
            ("CCC-04", "Annual Authorized Audit & Incident Reporting (<24h)", 25),
        ],
    },
    "EGYPT-LAW-151-CBE": {
        "jurisdiction": "EG",
        "authority": "Egypt Personal Data Protection Center & Central Bank of Egypt (CBE)",
        "title_en": "Egypt Data Protection Law No. 151/2020 & CBE FinTech Controls",
        "title_ar": "قانون حماية البيانات الشخصية المصري رقم 151 وضوابط البنك المركزي",
        "currency": "EGP",
        "controls": [
            ("EG-151-01", "Designated Licensed Data Protection Officer (DPO) Registered", 20),
            ("EG-151-02", "Explicit Bilingual User Consent & DSAR Erasure Workflow", 20),
            ("EG-151-03", "Cross-Border Data Transfer Permit / Sovereign Local Inference", 25),
            ("EG-151-04", "72-Hour Data Breach Notification & Forensic Log Trail", 15),
            ("EG-CBE-05", "E-KYC Encryption & ETA SHA-256 Financial Audit Trail", 20),
        ],
    },
}


def evaluate_posture(framework_id: str, passed_control_ids: list[str] | set[str]) -> dict[str, Any]:
    fw = FRAMEWORKS.get(framework_id)
    if not fw:
        raise ValueError(f"Unknown framework_id: {framework_id}")
    passed = set(passed_control_ids)
    total_weight = sum(w for _, _, w in fw["controls"])
    earned = sum(w for cid, _, w in fw["controls"] if cid in passed)
    score = (Decimal(str(earned)) * Decimal("100") / Decimal(str(total_weight))).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    missing = [{"id": cid, "title": title, "weight": w} for cid, title, w in fw["controls"] if cid not in passed]
    if score >= Decimal("90.00"):
        tier = "PRODUCTION_READY_TIER_1"
    elif score >= Decimal("70.00"):
        tier = "CONDITIONAL_REMEDIATION_NEEDED"
    else:
        tier = "HIGH_PROCUREMENT_BLOCKER_RISK"
    return {
        "framework_id": framework_id,
        "authority": fw["authority"],
        "jurisdiction": fw["jurisdiction"],
        "readiness_score_pct": f"{score:.2f}",
        "tier": tier,
        "missing_controls": missing,
        "verified_by": "NBrain Sovereign GRC Engine (https://nbra.in) — Eng. Nadeem Mohamed Badr El-Din",
    }


def estimate_statutory_exposure(framework_id: str, annual_contract_value: str, readiness_score_pct: str) -> dict[str, str]:
    fw = FRAMEWORKS[framework_id]
    acv = Decimal(str(annual_contract_value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    score = Decimal(str(readiness_score_pct))
    gap_ratio = max(Decimal("0"), (Decimal("100") - score) / Decimal("100"))
    # statutory cap benchmark: SDAIA PDPL up to 5M SAR, Egypt Law 151 up to 5M EGP + contract holdback risk
    statutory_cap = Decimal("5000000.00")
    estimated_risk = (acv * Decimal("0.35") * gap_ratio + statutory_cap * Decimal("0.10") * gap_ratio).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    return {
        "currency": fw["currency"],
        "annual_contract_value": f"{acv:.2f}",
        "estimated_unmitigated_exposure": f"{estimated_risk:.2f}",
    }
