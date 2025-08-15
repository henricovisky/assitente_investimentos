import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, DECIMAL, DATETIME

# Load environment variables from .env file
load_dotenv()

class DatabaseManager:
    def __init__(self):
        self.user = os.getenv("DB_USER")
        self.password = os.getenv("DB_PASSWORD")
        self.host = os.getenv("DB_HOST")
        self.database = os.getenv("DB_NAME")
        self.connection_string = f'mysql+pymysql://{self.user}:{self.password}@{self.host}/{self.database}'
        self.engine = create_engine(self.connection_string)
        self.metadata = MetaData()

    def create_tables(self):
        # Cria a tabela 'funds_acoes' com todas as colunas necessárias
        funds_acoes = Table('funds_acoes', self.metadata,
            Column('id', Integer, primary_key=True),
            Column('update', DATETIME),
            Column('Papel', String(10)),
            Column('Cotação', DECIMAL(10, 2)),
            Column('P/L', DECIMAL(10, 2)),
            Column('P/VP', DECIMAL(10, 2)),
            Column('PSR', DECIMAL(10, 2)),
            Column('Div.Yield', DECIMAL(10, 5)),
            Column('P/Ativo', DECIMAL(10, 2)),
            Column('P/Cap.Giro', DECIMAL(10, 2)),
            Column('P/EBIT', DECIMAL(10, 2)),
            Column('P/Ativ Circ.Liq', DECIMAL(10, 2)),
            Column('EV/EBIT', DECIMAL(10, 2)),
            Column('EV/EBITDA', DECIMAL(10, 2)),
            Column('Mrg Ebit', DECIMAL(10, 2)),
            Column('Mrg. Líq.', DECIMAL(10, 2)),
            Column('Liq. Corr.', DECIMAL(10, 2)),
            Column('ROIC', DECIMAL(10, 5)),
            Column('ROE', DECIMAL(10, 5)),
            Column('Liq.2meses', DECIMAL(16, 2)),
            Column('Patrim. Líq', DECIMAL(16, 2)),
            Column('Dív.Brut/ Patrim.', DECIMAL(10, 2)),
            Column('Cresc. Rec.5a', DECIMAL(10, 2))
        )

        formula_magica = Table('formula_magica', self.metadata,
            Column('id', Integer, primary_key=True),
            Column('update', DATETIME),  # You might want to specify the data type and default value
            Column('Papel', String(10)),
            Column('Cotação', DECIMAL(10, 2)),
            Column('P/L', DECIMAL(10, 2)),
            Column('Div.Yield', DECIMAL(10, 5)),
            Column('Mrg. Líq.', DECIMAL(10, 4)),  # Adjusted to accommodate the precision
            Column('ROIC', DECIMAL(10, 5)),
            Column('ROE', DECIMAL(10, 5)),
            Column('Ordem P/L', Integer),
            Column('Ordem ROE', Integer),
            Column('Score', Integer),
            Column('Div. 5A', DECIMAL(10, 5)),
            Column('PJ', DECIMAL(10, 4)),
            Column('Setor', String(50)),  # Adjusted to accommodate the length
            Column('Seg', String(50)),  # Adjusted to accommodate the length
            Column('Nome Curto', String(50))  # Adjusted to accommodate the length
        )

        self.metadata.create_all(self.engine)

    def insert_data(self, df, table_name):
        df.to_sql(table_name, con=self.engine, if_exists='append', index=False)
        
    def replace_data(self, df, table_name):
        df.to_sql(table_name, con=self.engine, if_exists='replace', index=False)
