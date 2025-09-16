from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
from surprise import Dataset, Reader, SVDpp
from surprise.model_selection import train_test_split
from surprise import accuracy
import uvicorn
import os

app = FastAPI()

# Caminho do Excel
EXCEL_PATH = "lojaPET.xlsx"

# Treinamento do modelo (executado na inicialização)
def treinar_modelo():
    if not os.path.exists(EXCEL_PATH):
        raise FileNotFoundError("Arquivo lojaPET.xlsx não encontrado")

    df = pd.read_excel(EXCEL_PATH, sheet_name=1)
    df = df[df["Fluxo"] == "Entrada"]
    df = df[(df['Qtd'] >= 1) & (df['Qtd'] <= 15)]
    df = df.dropna()

    reader = Reader(rating_scale=(1, 15))
    dataset = Dataset.load_from_df(df[['Cliente', 'Produto', 'Qtd']], reader)
    trainset = dataset.build_full_trainset()

    model = SVDpp()
    model.fit(trainset)

    anti_testset = trainset.build_anti_testset()
    previsoes = model.test(anti_testset)
    df_pred = pd.DataFrame(previsoes)
    df_pred = df_pred.sort_values('est', ascending=False).groupby('uid').head(3)
    return model, df_pred

modelo, predicoes = treinar_modelo()

@app.get("/recomendar/{cliente_id}")
def recomendar(cliente_id: str):
    recomendados = predicoes[predicoes['uid'] == cliente_id]
    if recomendados.empty:
        raise HTTPException(status_code=404, detail="Cliente não encontrado ou sem recomendações")

    return {
        "cliente": cliente_id,
        "recomendacoes": [
            {"produto": row['iid'], "score": round(row['est'], 2)}
            for _, row in recomendados.iterrows()
        ]
    }

# Para rodar localmente com: uvicorn main:app --reload
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
