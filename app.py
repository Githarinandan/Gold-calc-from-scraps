from flask import Flask, render_template, request

app = Flask(__name__)

# Constants for calculations (Estimates based on recycling data)
YIELD_RATES = {
    "high_motherboard": 0.25,  # grams of gold per kg
    "low_motherboard": 0.10,   # grams of gold per kg
    "ram_cpu": 0.50,           # grams of gold per kg
    "mixed_ewaste": 0.05       # grams of gold per kg
}

GOLD_PRICE_PER_GRAM = 85.00  # Approximate market value in USD (2026 estimate)
CO2_SAVED_PER_KG = 2.1       # kg of CO2 saved per kg of e-waste recycled

@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    if request.method == "POST":
        try:
            scrap_weight = float(request.form.get("weight", 0))
            scrap_type = request.form.get("scrap_type")
            
            if scrap_weight <= 0:
                return render_template("index.html", error="Weight must be greater than zero.")

            # 1. Gold Estimation
            yield_rate = YIELD_RATES.get(scrap_type, 0.05)
            estimated_gold = scrap_weight * yield_rate
            financial_value = estimated_gold * GOLD_PRICE_PER_GRAM
            
            # 2. Chemical Volume Calculations (Aqua Regia Framework)
            # Roughly 200 mL of total acid solution per kg of processed components
            total_acid_volume_ml = scrap_weight * 200 
            
            # Aqua Regia is a 3:1 volumetric ratio of HCl to HNO3
            hcl_volume = total_acid_volume_ml * 0.75
            hno3_volume = total_acid_volume_ml * 0.25
            
            # 3. Refining & Precipitation Chemicals
            # Urea is added to neutralize residual Nitric acid (~0.05g per mL of HNO3 used)
            urea_required_g = hno3_volume * 0.05
            
            # Sodium Metabisulfite (SMB) reduces dissolved gold ions to metallic gold powder
            # Stoichiometrically requires ~1.5g of SMB per 1g of targeted gold
            smb_required_g = estimated_gold * 1.5
            
            # 4. Environmental Impact & Waste Management
            co2_saved = scrap_weight * CO2_SAVED_PER_KG
            # Bicarbonate mass needed to safely treat leftover acid volumes
            bicarbonate_g = hcl_volume * 0.12 

            results = {
                "weight": scrap_weight,
                "scrap_type": scrap_type.replace("_", " ").title(),
                "gold_g": round(estimated_gold, 4),
                "value_usd": round(financial_value, 2),
                "hcl_ml": round(hcl_volume, 2),
                "hno3_ml": round(hno3_volume, 2),
                "urea_g": round(urea_required_g, 2),
                "smb_g": round(smb_required_g, 2),
                "co2_saved_kg": round(co2_saved, 2),
                "bicarbonate_g": round(bicarbonate_g, 2),
                
                # Scientific Concentrations for concentrated lab reagents
                "hcl_molarity": "12.0 M",
                "hcl_molality": "16.1 m",
                "hno3_molarity": "16.0 M",
                "hno3_molality": "33.8 m"
            }
        except ValueError:
            return render_template("index.html", error="Please enter a valid weight number.")

    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)