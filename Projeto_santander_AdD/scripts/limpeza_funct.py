def limpeza_da_base(df):
    '''
    função simples para limpar a base de dados
    Paramêtros: df - dataframe para ser limpo
    Retorna: dataframe limpo
    Args:
        df(pandas.DataFrame): dataframe para ser limpo
    Raises:
        Exception: Erro ao ler o arquivo de dados
    '''
    import pandas as pd
    try:
        df = pd.read_csv(df)
        df = df.dropna(df)
        df = df.drop_duplicates(df)
    except Exception as e:
        print(f"Erro ao ler o arquivo: {e}")
        return None

if __name__ == "__main__":
    df = limpeza_da_base("data.csv")
    print(df)