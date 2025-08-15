import pandas as pd

class FiiFormulaFilter:
    def __init__(self, cotacao_limit=200, liquidez_limit=500000, vacancia_limit=15, dividend_yield_lower=6, dividend_yield_upper=20):
        self.cotacao_limit = cotacao_limit
        self.liquidez_limit = liquidez_limit
        self.vacancia_limit = vacancia_limit
        self.dividend_yield_lower = dividend_yield_lower
        self.dividend_yield_upper = dividend_yield_upper

    def apply_filters(self, df):
        """Applies filters to the FII DataFrame."""

        Vaq = df[
            (df['Cotação'] <= self.cotacao_limit) &
            (df['Liquidez'] >= self.liquidez_limit) &
            (df['Vacância Média'] <= self.vacancia_limit) &
            (df['Dividend Yield'] >= self.dividend_yield_lower) &
            (df['Dividend Yield'] <= self.dividend_yield_upper)
        ].copy()

        # Aplicação da fórmula de Fii Hibrid

        FiiT = Vaq[Vaq['Qtd de imóveis'] >= 0].copy()

        Opvp = FiiT.sort_values(by='P/VP', ascending=True).reset_index(drop=True)
        Opvp['Ordem P/VP'] = Opvp.index

        Offo = Opvp.sort_values(by='Dividend Yield', ascending=False).reset_index(drop=True)
        Offo['Ordem Dividend Yield'] = Offo.index

        Offo['Score'] = Offo['Ordem P/VP'] + Offo['Ordem Dividend Yield']
        FiiT = Offo.sort_values(by='Score', ascending=True)

        FiiT = FiiT.reset_index(drop=True)

        return FiiT