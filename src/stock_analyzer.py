import yfinance as yf
import pandas as pd
import time

class StockAnalyzer:
    def __init__(self, sleep_time=0.4):
        self.sleep_time = sleep_time

    def fetch_stock_info(self, tickers, verify=True):  # Adicione o parâmetro verify
        """
        Busca informações adicionais sobre as ações usando yfinance.

        Args:
            tickers (list): Lista de tickers (ex: ['PETR4.SA', 'VALE3.SA']).
            verify (bool):  Verificar o certificado SSL.  Default é True.

        Returns:
            pd.DataFrame: DataFrame com as informações das ações.
        """
        infos = []
        for ticker in tickers:
            try:
                ticker_data = yf.Ticker(ticker)
                ticker_data.session.verify = verify  # Define a verificação SSL na sessão
                time.sleep(self.sleep_time)
                info = ticker_data.info
                info_normalized = pd.json_normalize(info)
                info_normalized['ticker'] = ticker
                infos.append(info_normalized)
                print(f"{ticker} ok")
            except Exception as e:
                print(f"Erro ao buscar informações para {ticker}: {e}")
                info_normalized = pd.DataFrame([{"error": str(e), "ticker": ticker}])
                infos.append(info_normalized)

        infos_df = pd.concat(infos, ignore_index=True)
        return infos_df

    def apply_filters(self, df):
        """
        Aplica filtros no DataFrame de ações.

        Args:
            df (pd.DataFrame): DataFrame com os dados das ações.

        Returns:
            pd.DataFrame: DataFrame com as ações filtradas.
        """
        df = df[
            ~(df['sector'].isin(['Consumer Cyclical', 'Healthcare', 'Real Estate', 'Technology'])) &
            ~(df['industry'].isin(['Residencial Construction', 'Steel', 'Household & Personal Products']))
        ]
        return df
