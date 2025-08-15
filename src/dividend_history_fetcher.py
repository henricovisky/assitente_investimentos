import yfinance as yf
import pandas as pd
import time
from datetime import datetime

class DividendHistoryFetcher:
    def __init__(self, sleep_time=0.5):
        self.sleep_time = sleep_time

    def fetch_dividends(self, tickers, num_years=3):
        """
        Busca o histórico de dividendos para uma lista de tickers nos últimos N anos.

        Args:
            tickers (list): Lista de tickers (ex: ['PETR4.SA', 'VALE3.SA']).
            num_years (int): Número de anos para buscar os dividendos.

        Returns:
            pd.DataFrame: DataFrame com o histórico de dividendos.
        """
        dividend_data = {}
        current_year = datetime.now().year
        years = [str(current_year - i) for i in range(num_years)]

        for ticker in tickers:
            try:
                ticker_data = yf.Ticker(ticker)
                time.sleep(self.sleep_time)
                dividends = ticker_data.dividends
                if not isinstance(dividends.index, pd.DatetimeIndex):
                    dividends.index = pd.to_datetime(dividends.index)

                yearly_dividends = {}
                for year in years:
                    if str(year) in dividends.index.year.astype(str).values:
                        total_div = dividends[dividends.index.year == int(year)].sum()
                        yearly_dividends[year] = total_div
                    else:
                        yearly_dividends[year] = 0.0
                dividend_data[ticker] = yearly_dividends

            except Exception as e:
                print(f"Erro ao buscar dividendos para {ticker}: {e}")
                dividend_data[ticker] = {year: 0.0 for year in years}

        return pd.DataFrame(dividend_data).T

    def calculate_pj(self, dividend_df, years, rate=0.08):
        """
        Calcula o Preço Justo (PJ) com base no histórico de dividendos.

        Args:
            dividend_df (pd.DataFrame): DataFrame com o histórico de dividendos.
            years (list): Lista de anos considerados no cálculo.
            rate (float): Taxa de desconto utilizada no cálculo do PJ.

        Returns:
            pd.Series: Série com o Preço Justo calculado para cada ticker.
        """
        num_years = len(years)
        average_dividend = dividend_df.sum(axis=1) / num_years
        pj = average_dividend / rate
        return pj