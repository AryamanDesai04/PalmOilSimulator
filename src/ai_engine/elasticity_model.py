class ElasticityModel:
    """
    Simple elasticity model for demonstration
    """
    def predict(self, tariff_change, price_index, farmer_income):
        # Dummy model: small adjustments
        new_income = farmer_income * (1 + 0.05 * tariff_change)
        new_price = price_index * (1 + 0.03 * tariff_change)
        return new_income, new_price
