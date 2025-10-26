import numpy as np


class ElasticityModel:
    def __init__(self):
        pass

    def predict(self, tariff_change, price_index, farmer_income):
        """
        Predict farmer income and domestic price based on tariff change and price index
        """
        # Basic elasticity multipliers
        price_effect = price_index * (1 + 0.01 * tariff_change)
        income_effect = farmer_income * (1 + 0.02 * tariff_change)

        # Add mild random noise for realistic simulation
        price_effect += np.random.normal(0, 1)
        income_effect += np.random.normal(0, 100)

        return income_effect, price_effect


class ScenarioSimulator:
    def __init__(self):
        self.elasticity_model = ElasticityModel()

    def simulate(self, tariff_change, scenario_type, row):
        """
        Run single scenario simulation based on region-level data
        """
        factor = {"optimistic": 1.1, "pessimistic": 0.9, "realistic": 1.0}[scenario_type]
        tariff_adj = tariff_change * factor

        income, price = self.elasticity_model.predict(
            tariff_adj, row["price_index"], row["farmer_income"]
        )
        import_vol = row["import_volume"] * (1 - 0.01 * tariff_adj)

        return income, price, import_vol
