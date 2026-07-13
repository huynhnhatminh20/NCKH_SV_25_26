import os
import re
from typing import Dict

import fitz
import requests


CPG_URLS = {
    "diabetes": "https://www.healthquality.va.gov/guidelines/CD/diabetes/VADoD-Diabetes-CPG-Provider-Summary_final_508.pdf",
    "hypertension": "https://www.healthquality.va.gov/guidelines/CD/htn/VADoDHypertensionCPG508Corrected792020.pdf",
    "copd": "https://www.healthquality.va.gov/guidelines/CD/copd/VADoDCOPDCPGFinal508.pdf",
    "ckd": "https://www.healthquality.va.gov/guidelines/CD/ckd/CKD-CPG_2025-Guideline_final_20250509.pdf",
    "dyslipidemia": "https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/lipids/Lipids-CPG_2025-Guideline_final_20260106.pdf",
    "obesity": "https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/CD/obesity/OBE-CPG_2025-Guideline_final_20251105.pdf",
}


def download_pdf(url: str, save_path: str) -> bool:
    try:
        response = requests.get(url, timeout=120, stream=True, verify=False)
        response.raise_for_status()
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(8192):
                f.write(chunk)
        return True
    except Exception:
        return False


def extract_text_from_pdf(pdf_path: str) -> str:
    try:
        doc = fitz.open(pdf_path)
        parts = []
        for page in doc:
            text = page.get_text()
            text = re.sub(r"\n+", "\n", text)
            text = re.sub(r"[ \t]+", " ", text)
            parts.append(text)
        doc.close()
        full = "\n".join(parts)
        return re.sub(r"\n{3,}", "\n\n", full)
    except Exception:
        return ""


def load_cpg_documents(data_dir: str) -> Dict[str, str]:
    os.makedirs(data_dir, exist_ok=True)
    documents = {}
    for name, url in CPG_URLS.items():
        pdf_path = os.path.join(data_dir, f"{name}.pdf")
        if not os.path.exists(pdf_path):
            if not download_pdf(url, pdf_path):
                continue
        text = extract_text_from_pdf(pdf_path)
        if text:
            documents[name] = text
    return documents

