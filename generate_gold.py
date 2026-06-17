import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql://postgres:root@localhost:5432/postgres")

query = """
SELECT
    users.id,
    users.nome,
    users.email,
    users.data_nascimento,
    users.genero,
    users.cep,
    cep_info.logradouro,
    cep_info.complemento,
    cep_info.bairro,
    cep_info.localidade,
    cep_info.uf,
    cep_info.estado,
    cep_info.regiao
FROM users
INNER JOIN cep_info ON users.cep = cep_info.cep
"""

df = pd.read_sql(query, engine)
df.to_parquet("03-gold-enriched/gold_users_enriched.parquet", index=False)
print(f"Gold gerado com {len(df)} registros!")