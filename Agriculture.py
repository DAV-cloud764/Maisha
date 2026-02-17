# kisarawe_dss.py

import matplotlib.pyplot as plt
from datetime import date

# -------------------------
# 1. Crop Definitions for Kisarawe
# -------------------------
CROPS = {
    "Cassava": {"pH": (5.5, 7.0), "moisture": 35, "rainfall": 1000, "base_yield": 8.0},
    "Maize":   {"pH": (5.8, 7.0), "moisture": 30, "rainfall": 800, "base_yield": 5.5},
    "Rice":    {"pH": (5.0, 6.5), "moisture": 40, "rainfall": 1200, "base_yield": 6.0},
    "Sorghum": {"pH": (5.5, 7.2), "moisture": 25, "rainfall": 600, "base_yield": 3.2},
    "SweetPotato": {"pH": (5.8, 6.5), "moisture": 30, "rainfall": 700, "base_yield": 4.0},
    "CashewNut": {"pH": (6.0, 7.5), "moisture": 25, "rainfall": 900, "base_yield": 2.5},
    "Coconut": {"pH": (6.0, 8.0), "moisture": 30, "rainfall": 1000, "base_yield": 10.0},
    "Mango":   {"pH": (6.0, 7.5), "moisture": 25, "rainfall": 800, "base_yield": 5.0}
}

# -------------------------
# 2. Field Data Structure
# -------------------------
class Plot:
    def __init__(self, plot_id, soil_pH, soil_moisture, nutrients,
                 temperature, rainfall, humidity, pest_incidents):
        self.plot_id = plot_id
        self.soil_pH = soil_pH
        self.soil_moisture = soil_moisture
        self.nutrients = nutrients
        self.temperature = temperature
        self.rainfall = rainfall
        self.humidity = humidity
        self.pest_incidents = pest_incidents
        self.recorded_on = date.today()

# -------------------------
# 3. DSS Analysis Functions
# -------------------------
def recommend_crop(plot):
    scores = {}
    for crop, rules in CROPS.items():
        score = 0
        pH_low, pH_high = rules["pH"]
        if pH_low <= plot.soil_pH <= pH_high:
            score += 1
        if plot.soil_moisture >= rules["moisture"]:
            score += 1
        if plot.rainfall >= rules["rainfall"]:
            score += 1
        # nutrient contribution
        score += (plot.nutrients / 10)
        scores[crop] = score
    return max(scores, key=scores.get)

def irrigation_advice(plot):
    if plot.soil_moisture < 30:
        return "Irrigate recommended soon"
    elif plot.soil_moisture < 40:
        return "Monitor soil; partial irrigation may help"
    else:
        return "No irrigation needed"

def predict_yield(plot, crop_name):
    base = CROPS[crop_name]["base_yield"]
    moisture_factor = plot.soil_moisture / 40
    rain_factor = plot.rainfall / 1200
    nutrient_factor = plot.nutrients / 10
    return round(base * moisture_factor * rain_factor * nutrient_factor, 2)

def pest_risk(plot):
    risks = [k for k, v in plot.pest_incidents.items() if v]
    if risks:
        return f"High risk: {', '.join(risks)}"
    return "Low pest/disease risk"

# -------------------------
# 4. DSS Report Function
# -------------------------
def generate_report(plot):
    rec_crop = recommend_crop(plot)
    irr = irrigation_advice(plot)
    pest_status = pest_risk(plot)
    yld = predict_yield(plot, rec_crop)

    print(f"\n=== DSS Report for {plot.plot_id} (Recorded on {plot.recorded_on}) ===")
    print(f"Recommended Crop: {rec_crop}")
    print(f"Irrigation Advice: {irr}")
    print(f"Pest/Disease Risk: {pest_status}")
    print(f"Estimated Yield (t/ha): {yld}")

    return plot.plot_id, plot.soil_moisture

# -------------------------
# 5. Example Execution
# -------------------------
if __name__ == "__main__":
    # Define multiple plots
    plots = [
        Plot(
            plot_id="PlotA",
            soil_pH=6.5,
            soil_moisture=38,
            nutrients=8,
            temperature=29,
            rainfall=1400,
            humidity=70,
            pest_incidents={"CBSD": False, "Weevil": False}
        ),
        Plot(
            plot_id="PlotB",
            soil_pH=5.9,
            soil_moisture=28,
            nutrients=6,
            temperature=27,
            rainfall=900,
            humidity=65,
            pest_incidents={"CBSD": True, "Weevil": False}
        )
    ]

    # Generate DSS reports
    moisture_chart = {}
    for p in plots:
        plot_id, moisture = generate_report(p)
        moisture_chart[plot_id] = moisture

    # Visualize soil moisture
    print(f"\nCreating chart with data: {moisture_chart}")
    plt.figure(figsize=(10, 6))
    plt.bar(moisture_chart.keys(), moisture_chart.values(), color='green')
    plt.title('Soil Moisture per Plot (%) - Kisarawe DSS')
    plt.xlabel('Plot ID')
    plt.ylabel('Soil Moisture (%)')
    
    # Save the chart
    chart_filename = 'soil_moisture_chart.png'
    try:
        plt.savefig(chart_filename, dpi=150, bbox_inches='tight')
        print(f"Chart successfully saved as '{chart_filename}'")
    except Exception as e:
        print(f"Error saving chart: {e}")
    
    # Try to show (may not work in headless environment)
    try:
        plt.show()
    except:
        print("Display not available - chart saved to file instead")
