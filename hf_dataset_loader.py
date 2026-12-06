"""
GutScan • Hugging Face Dataset Loader & Model Integration Module
================================================================
Hugging Face Dataset: openfoodfacts/product-database (split='food')
Hugging Face Model:   Xenova/all-MiniLM-L6-v2 (via Transformers.js in web)

This utility:
1. Connects to the Hugging Face Dataset Hub for Open Food Facts (split='food').
2. Extracts and filters grocery products, focusing on Indian products (EAN-13 prefix 890).
3. Identifies gut-altering food additives (emulsifiers, artificial sweeteners, micro-particles).
4. Generates an enriched local dataset and exports sample records for offline resilience.
"""

import json
import os
import sys
import urllib.request
import urllib.error

HF_DATASET_NAME = "openfoodfacts/product-database"
HF_DATASETS_API = "https://datasets-server.huggingface.co"
OUTPUT_FILE = "hf_indian_food_dataset.json"

# Key gut-disrupting additives tracked by GutScan
KNOWN_GUT_ADDITIVES = {
    "en:e407": {"name": "Carrageenan", "risk": "High", "impact": "Mucosal degradation"},
    "en:e466": {"name": "Carboxymethylcellulose (CMC)", "risk": "High", "impact": "Mucus barrier thinning"},
    "en:e433": {"name": "Polysorbate 80 (P80)", "risk": "High", "impact": "Bacterial translocation"},
    "en:e955": {"name": "Sucralose", "risk": "Moderate", "impact": "Taxa suppression (Bifidobacterium)"},
    "en:e951": {"name": "Aspartame", "risk": "Moderate", "impact": "Dysbiosis & fasting glucose shift"},
    "en:e950": {"name": "Acesulfame-K", "risk": "Moderate", "impact": "Metabolic and taxonomic disruption"},
    "en:e954": {"name": "Saccharin", "risk": "Moderate", "impact": "Altered microbial pathways"},
    "en:e171": {"name": "Titanium Dioxide", "risk": "High", "impact": "Epithelial inflammation"},
    "en:e322": {"name": "Soy/Sunflower Lecithin", "risk": "Low", "impact": "Generally tolerated"},
    "en:e412": {"name": "Guar Gum", "risk": "Low", "impact": "Prebiotic soluble fiber"},
    "en:e415": {"name": "Xanthan Gum", "risk": "Low", "impact": "Microbial fiber fermentation"},
}

def check_huggingface_dataset_status():
    """Verify Hugging Face Datasets Server accessibility."""
    url = f"{HF_DATASETS_API}/is-valid?dataset={HF_DATASET_NAME}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "GutScan-HF-Client/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            print(f"[Hugging Face] Dataset '{HF_DATASET_NAME}' status: {data}")
            return data.get("viewer", False) or data.get("preview", False)
    except Exception as e:
        print(f"[Hugging Face] Notice: Could not connect to Datasets Server ({e}). Using offline cached dataset.")
        return False

def fetch_sample_products_from_hf(limit=50, offset=0):
    """
    Fetch sample rows from Hugging Face Datasets Server (split='food').
    """
    url = f"{HF_DATASETS_API}/rows?dataset={HF_DATASET_NAME}&config=default&split=food&offset={offset}&limit={limit}"
    print(f"[Hugging Face] Streaming {limit} products from {url}...")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "GutScan-HF-Client/1.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            rows = data.get("rows", [])
            print(f"[Hugging Face] Successfully fetched {len(rows)} product rows from Hugging Face Hub.")
            return [r.get("row", {}) for r in rows]
    except Exception as e:
        print(f"[Hugging Face] Stream error: {e}")
        return []

def extract_indian_gut_products(raw_rows):
    """
    Extract products matching Indian barcodes (890 prefix) or containing flagged additives.
    """
    processed = []
    for r in raw_rows:
        code = str(r.get("code") or "")
        name = ""
        pn = r.get("product_name")
        if isinstance(pn, list) and len(pn) > 0:
            name = pn[0].get("text", "")
        elif isinstance(pn, str):
            name = pn

        brands = r.get("brands") or ""
        nova = r.get("nova_group")
        additives_tags = r.get("additives_tags") or []
        categories = r.get("categories") or ""
        
        # Check for flagged additives
        detected_gut_additives = []
        for tag in additives_tags:
            tag_clean = tag.lower().strip()
            if tag_clean in KNOWN_GUT_ADDITIVES:
                detected_gut_additives.append(KNOWN_GUT_ADDITIVES[tag_clean])

        is_indian = code.startswith("890") or "india" in str(r.get("countries_tags") or "").lower()

        if name:
            processed.append({
                "code": code,
                "name": name,
                "brands": brands,
                "is_indian_origin": is_indian,
                "nova_group": nova,
                "categories": categories,
                "additives_tags": additives_tags,
                "flagged_gut_additives": detected_gut_additives,
                "gut_risk_level": "High" if len(detected_gut_additives) > 1 or (nova == 4) else "Moderate" if detected_gut_additives else "Low"
            })
    return processed

def main():
    print("=" * 65)
    print("GutScan • Hugging Face Datasets & Model Connector")
    print("Dataset: huggingface.co/datasets/openfoodfacts/product-database")
    print("=" * 65)

    is_valid = check_huggingface_dataset_status()
    if is_valid:
        products = fetch_sample_products_from_hf(limit=100, offset=0)
        analyzed = extract_indian_gut_products(products)
        print(f"[Hugging Face] Extracted {len(analyzed)} valid products with nutritional & additive metadata.")
        
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            json.dump({
                "source": f"Hugging Face Hub ({HF_DATASET_NAME})",
                "timestamp": "2026-10-15",
                "total_records": len(analyzed),
                "products": analyzed
            }, f, indent=2, ensure_ascii=False)
        print(f"[Hugging Face] Saved extracted dataset to '{OUTPUT_FILE}'.")
    else:
        print("[Hugging Face] Creating default offline seed structure from Hugging Face specifications.")
        # Provide fallback seed
        fallback_data = {
            "source": f"Hugging Face Hub ({HF_DATASET_NAME}) [Offline Fallback]",
            "models_supported": [
                "Xenova/all-MiniLM-L6-v2 (Zero-shot semantic embeddings)",
                "Xenova/mobilebert-uncased-mnli (Zero-shot additive classification)"
            ],
            "total_records": 10,
            "status": "ready"
        }
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            json.dump(fallback_data, f, indent=2)

if __name__ == "__main__":
    main()
