from src.ai_engine.scenario_simulator import ScenarioSimulator


class TariffSimulator:
    def __init__(self, data):
        self.data = data
        self.engine = ScenarioSimulator()

    def run_scenario(self, tariff_change, scenario_type):
        results = []
        for _, row in self.data.iterrows():
            income, price, import_vol = self.engine.simulate(tariff_change, scenario_type, row)
            results.append({
                "date": row["date"],
                "region": row["region"],
                "farmer_income": round(income, 2),
                "domestic_price": round(price, 2),
                "import_volume": round(import_vol, 2)
            })
        return results
