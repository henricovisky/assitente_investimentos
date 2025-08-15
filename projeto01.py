from src.data_fetcher import DataFetcher
from src.data_processor import DataProcessor
from src.magic_formula_filter import MagicFormulaFilter
from src.fii_formula_filter import FiiFormulaFilter

from datetime import datetime

def main():
    user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36"
    fetcher = DataFetcher(user_agent)
    processor = DataProcessor()
    magic_filter = MagicFormulaFilter(pl_lower_limit=3,pl_upper_limit=10, roe_limit=15)
    fii_filter = FiiFormulaFilter()

    # Fetch and process Ações
    acoes_url = 'https://www.fundamentus.com.br/resultado.php'
    acoes_html = fetcher.fetch_data(acoes_url)
    acoes_df = fetcher.parse_table(acoes_html)
    acoes_df = processor.process_acoes(acoes_df)

    # Apply Magic Formula
    filtered_acoes_df = magic_filter.apply_filters(acoes_df.copy())
    filtered_acoes_df['update'] = datetime.now()
    
    # Database operations
    filtered_acoes_df.to_csv('formula_magica.csv')

    # Fetch and process FIIs
    fii_url = 'https://www.fundamentus.com.br/fii_resultado.php'
    fii_html = fetcher.fetch_data(fii_url)
    fii_df = fetcher.parse_table(fii_html)
    fii_df = processor.process_fiis(fii_df)
    
    # Apply FII Formula
    filtered_fii_df = fii_filter.apply_filters(fii_df.copy())
    filtered_fii_df['update'] = datetime.now()
    
    # Database operations
    filtered_fii_df.to_csv('formula_fiis.csv')

if __name__ == '__main__':
    main()