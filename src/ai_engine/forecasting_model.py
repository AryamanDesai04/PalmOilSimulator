import numpy as np

class ForecastingModel:
    """
    Placeholder forecasting model
    Predicts farmer income, domestic price, import volume
    Includes confidence intervals
    """

    def predict(self, tariff_change, price_index, farmer_income, import_vol):
        # Base effects
        price_effect = price_index * (1 + 0.01 * tariff_change)
        income_effect = farmer_income * (1 + 0.02 * tariff_change)
        import_effect = import_vol * (1 - 0.01 * tariff_change)

        # Confidence intervals
        price_ci = (price_effect * 0.95, price_effect * 1.05)
        income_ci = (income_effect * 0.95, income_effect * 1.05)
        import_ci = (import_effect * 0.95, import_effect * 1.05)

        return {
            "income": income_effect,
            "income_ci": income_ci,
            "price": price_effect,
            "price_ci": price_ci,
            "import_vol": import_effect,
            "import_ci": import_ci
        }
