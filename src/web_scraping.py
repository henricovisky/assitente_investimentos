from bs4 import BeautifulSoup
import requests
import pandas as pd
from typing import List, Dict, Optional
import logging

class WebScraping:
    """
    Classe responsável por extrair dados financeiros de sites de investimentos.
    """
    
    def __init__(self):
        """Inicializa as URLs e o user agent para as requisições."""
        self.urls = {
            "acoes": "https://www.fundamentus.com.br/resultado.php",
            "fii": "https://www.fundamentus.com.br/fii_resultado.php"
        }
        self.agent = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36"
        }
        self.logger = self._setup_logger()
    
    def acoes_fundamentus(self) -> Optional[pd.DataFrame]:
        """
        Extrai dados de ações do site Fundamentus.
        
        Returns:
            DataFrame com os dados das ações ou None em caso de erro
        """
        html = self._fazer_requisicao(self.urls["acoes"])
        if not html:
            return None
            
        df = self._extrair_tabela(html)
        if df is None:
            return None
            
        # Lista de colunas de Ações com %
        colunas_percentuais = ["Div.Yield", "ROIC", "Mrg Ebit", "Mrg. Líq.", "ROE", "Cresc. Rec.5a"]
        df = self._processar_colunas_percentuais(df, colunas_percentuais)
        
        if df is not None and "ROE" in df.columns:
            df["ROE"] = df["ROE"].round(2)
            
        return df
    
    def fiis_fundamentus(self) -> Optional[pd.DataFrame]:
        """
        Extrai dados de Fundos de Investimento Imobiliário (FIIs) do site Fundamentus.
        
        Returns:
            DataFrame com os dados dos FIIs ou None em caso de erro
        """
            
        html = self._fazer_requisicao(self.urls["fii"])
        if not html:
            return None
            
        df = self._extrair_tabela(html)
        if df is None:
            return None
            
        # Lista de colunas de FIIs com %
        colunas_percentuais = ['Dividend Yield', 'FFO Yield', 'Vacância Média', 'Cap Rate']
        df = self._processar_colunas_percentuais(df, colunas_percentuais)
            
        return df
    
    def _setup_logger(self) -> logging.Logger:
        """Configura o logger para a classe."""
        logger = logging.getLogger(__name__)
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            logger.setLevel(logging.INFO)
        return logger
    
    def _fazer_requisicao(self, url: str) -> Optional[str]:
        """
        Realiza uma requisição HTTP para a URL especificada.
        
        Args:
            url: URL para fazer a requisição
            
        Returns:
            Conteúdo HTML da página ou None em caso de erro
        """
        try:
            resposta = requests.get(url, headers=self.agent)
            resposta.raise_for_status()  # Levanta exceção para códigos de erro HTTP
            return resposta.text
        except requests.RequestException as e:
            self.logger.error(f"Erro ao fazer requisição para {url}: {e}")
            return None
    
    def _extrair_tabela(self, html: str) -> Optional[pd.DataFrame]:
        """
        Extrai a primeira tabela de um conteúdo HTML.
        
        Args:
            html: Conteúdo HTML da página
            
        Returns:
            DataFrame com os dados da tabela ou None em caso de erro
        """
        try:
            soup = BeautifulSoup(html, "lxml")
            tabela = soup.find_all("table")[0]
            df = pd.read_html(str(tabela), decimal=",", thousands=".")[0]
            return df
        except Exception as e:
            self.logger.error(f"Erro ao extrair tabela: {e}")
            return None
    
    def _processar_colunas_percentuais(self, df: pd.DataFrame, colunas: List[str]) -> pd.DataFrame:
        """
        Processa colunas que contêm valores percentuais.
        
        Args:
            df: DataFrame a ser processado
            colunas: Lista de nomes de colunas para processar
            
        Returns:
            DataFrame com as colunas processadas
        """
        if df is None:
            return None
            
        try:
            for coluna in colunas:
                if coluna in df.columns:
                    df[coluna] = df[coluna].str.replace("%", "", regex=False)
                    df[coluna] = df[coluna].str.replace(".", "", regex=False)
                    df[coluna] = df[coluna].str.replace(",", ".", regex=False)
                    df[coluna] = df[coluna].astype(float) / 100
            return df
        except Exception as e:
            self.logger.error(f"Erro ao processar colunas percentuais: {e}")
            return None