import pandas as pd

class MagicFormulaFilter:
    def __init__(self, price_limit=100, liquidity_limit=1000000, debt_equity_limit=4, roe_limit=0.13, pl_lower_limit=3, pl_upper_limit=10, marg_liq=10, exclude_tickers=['PETR4', 'PETR3', 'VALE3', 'JBSS3']):
        self.price_limit = price_limit
        self.liquidity_limit = liquidity_limit
        self.debt_equity_limit = debt_equity_limit
        self.roe_limit = roe_limit
        self.pl_lower_limit = pl_lower_limit
        self.pl_upper_limit = pl_upper_limit
        self.marg_liq = marg_liq
        self.exclude_tickers = exclude_tickers

    def apply_filters(self, df):
        """
        Aplica os filtros da fórmula mágica em um DataFrame de ações.

        Args:
            df (pd.DataFrame): DataFrame com os dados das ações.

        Returns:
            pd.DataFrame: DataFrame com as ações filtradas e ordenadas pela fórmula mágica.
        """
        filtros = df[
            (df['Cotação'] <= self.price_limit) &
            (df['Liq.2meses'] >= self.liquidity_limit) &
            (df['Dív.Brut/ Patrim.'] <= self.debt_equity_limit) &
            (df['ROE'] >= self.roe_limit) &
            (df['P/L'] > self.pl_lower_limit) &
            (df['P/L'] < self.pl_upper_limit) &
            ((df['Mrg. Líq.'] >= self.marg_liq) | (df['Mrg. Líq.'] == 0)) &
            ~(df['Papel'].isin(self.exclude_tickers))
        ]

        Olp = filtros.sort_values(by='P/L', ascending=True).reset_index(drop=True)
        Olp['Ordem P/L'] = Olp.index

        Oroe = Olp.sort_values(by='ROE', ascending=False).reset_index(drop=True)
        Oroe['Ordem ROE'] = Oroe.index

        dados = Oroe.copy()  # Cria uma cópia para evitar SettingWithCopyWarning
        dados['Score'] = dados['Ordem P/L'] + dados['Ordem ROE']
        dados = dados.sort_values(by='Score', ascending=True)

        dados['PapelF'] = dados['Papel'].str[:4]
        Ac = dados.drop_duplicates(subset='PapelF')

        Ac = Ac.reset_index(drop=True)

        return Ac
