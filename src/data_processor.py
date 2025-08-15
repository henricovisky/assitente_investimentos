import pandas as pd

class DataProcessor:
    def process_acoes(self, df):
        columns = ['Div.Yield', 'ROIC', 'Mrg Ebit', 'Mrg. Líq.', 'ROE', 'Cresc. Rec.5a']
        for column in columns:
            df[column] = df[column].str.replace("%", "", regex=False)
            df[column] = df[column].str.replace(".", "", regex=False)
            df[column] = df[column].str.replace(",", ".", regex=False)
            df[column] = df[column].astype(float)
        df['ROE'] = df['ROE'].round(2)
        return df

    def process_fiis(self, df):
        columns = ['Dividend Yield', 'FFO Yield', 'Vacância Média', 'Cap Rate']
        for column in columns:
            df[column] = df[column].str.replace("%", "", regex=False)
            df[column] = df[column].str.replace(".", "", regex=False)
            df[column] = df[column].str.replace(",", ".", regex=False)
            df[column] = df[column].astype(float)
        return df
