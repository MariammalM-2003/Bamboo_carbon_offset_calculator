# app.py
from flask import Flask, render_template, request

app = Flask(__name__)

# Bamboo CO2 absorption rates (kg/plant/year) by species and location
species_data = {
    "Dendrocalamus strictus": 45,
    "Bambusa balcooa": 50,
    "Bambusa bambos": 40,
    "Dendrocalamus asper": 55
}

location_species_data = {
    "Tamil Nadu": ("Dendrocalamus strictus", 45),
    "Maharashtra": ("Bambusa bambos", 40),
    "Assam": ("Bambusa balcooa", 50),
    "Rajasthan": ("Dendrocalamus strictus", 38),
    "Kerala": ("Dendrocalamus asper", 55)
}

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        target_co2 = float(request.form['target_co2'])
        species = request.form['species']
        location = request.form['location']

        # Default to species value; override if location is selected
        absorption_rate = species_data.get(species, 45)
        if location in location_species_data:
            species, absorption_rate = location_species_data[location]

        plants_needed = target_co2 * 1000 / absorption_rate  # target in tons => kg
        land_required = plants_needed * 4 / 10000  # 4 sq.m per plant => hectares

        # Seasonal breakdown (assume equal for simplicity)
        seasonal_distribution = [plants_needed / 3] * 3
        seasonal_labels = ['Summer', 'Monsoon', 'Winter']
        seasonal_values = [round(p * absorption_rate / 3, 2) for p in seasonal_distribution]

        # Cost estimates
        maintenance_cost = plants_needed * 20
        irrigation_cost = land_required * 12000
        setup_cost = plants_needed * 10

        total_annual_cost = maintenance_cost + irrigation_cost
        total_initial_cost = setup_cost

        result = {
            "species": species,
            "absorption_rate": absorption_rate,
            "plants_needed": round(plants_needed),
            "land_required": round(land_required, 2),
            "location": location,
            "chart_labels": seasonal_labels,
            "chart_values": seasonal_values,
            "maintenance_cost": round(maintenance_cost, 2),
            "irrigation_cost": round(irrigation_cost, 2),
            "setup_cost": round(setup_cost, 2),
            "total_annual_cost": round(total_annual_cost, 2),
            "total_initial_cost": round(total_initial_cost, 2)
        }

        return render_template('index.html', result=result, species_list=species_data.keys(), locations=location_species_data.keys())

    return render_template('index.html', species_list=species_data.keys(), locations=location_species_data.keys())

if __name__ == '__main__':
    app.run(debug=True)
