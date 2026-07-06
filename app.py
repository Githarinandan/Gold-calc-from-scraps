from flask import Flask, render_template, request

app = Flask(__name__)

# Constants for calculations (Estimates based on recycling data)
YIELD_RATES = {
    "high_motherboard": 0.25,  # grams of gold per kg
    "low_motherboard": 0.10,
    "ram_cpu": 0.50,
    "mixed_ewaste": 0.05
}

GOLD_PRICE_PER_GRAM = 85.00  # Approximate value in USD (2026 estimate)
CO2_SAVED_PER_KG = 2.1  # kg of CO2 saved per kg of e-waste recycled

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
            
            # 2. Chemical Calculations (Aqua Regia method)
            # Standard stripping requires roughly 200 mL of total acid solution per kg of scrap metal
            total_acid_volume_ml = scrap_weight * 200 
            
            # Aqua Regia is a 3:1 ratio by volume of Hydrochloric Acid to Nitric Acid
            hcl_volume = total_acid_volume_ml * 0.75
            hno3_volume = total_acid_volume_ml * 0.25
            
            # 3. Environmental Impact
            co2_saved = scrap_weight * CO2_SAVED_PER_KG

            results = {
                "weight": scrap_weight,
                "scrap_type": scrap_type.replace("_", " ").title(),
                "gold_g": round(estimated_gold, 4),
                "value_usd": round(financial_value, 2),
                "hcl_ml": round(hcl_volume, 2),
                "hno3_ml": round(hno3_volume, 2),
                "co2_saved_kg": round(co2_saved, 2),
                "hcl_molarity": "12 M (Concentrated)",
                "hno3_molarity": "16 M (Concentrated)",
                "bicarbonate_g": round(hcl_volume * 0.1, 2) # Rough estimate for neutralization
            }
        except ValueError:
            return render_template("index.html", error="Please enter a valid weight number.")

    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)