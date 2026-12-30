from fastapi import FastAPI
from pydantic import BaseModel,conlist
from typing import List,Optional
import pandas as pd
from model import recommend, output_recommended_recipes

import os

# Get the absolute path of the dataset relative to this file
current_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(current_dir, '..', 'Data', 'dataset.csv')

dataset = pd.read_csv(data_path, compression='gzip')

app = FastAPI()


class params(BaseModel):
    n_neighbors:int=5
    return_distance:bool=False

class PredictionIn(BaseModel):
    nutrition_input: conlist(float, min_items=9, max_items=9) # type: ignore
    ingredients:list[str]=[]
    params:Optional[params]


class Recipe(BaseModel):
    Name:str
    CookTime:str
    PrepTime:str
    TotalTime:str
    RecipeIngredientParts:list[str]
    Calories:float
    FatContent:float
    SaturatedFatContent:float
    CholesterolContent:float
    SodiumContent:float
    CarbohydrateContent:float
    FiberContent:float
    SugarContent:float
    ProteinContent:float
    RecipeInstructions:list[str]

class PredictionOut(BaseModel):
    output: Optional[List[Recipe]] = None


@app.get("/")
def home():
    return {"health_check": "OK"}


# @app.post("/predict/",response_model=PredictionOut)
# def update_item(prediction_input:PredictionIn):
#     recommendation_dataframe=recommend(dataset,prediction_input.nutrition_input,prediction_input.ingredients,prediction_input.params.dict())
#     output=output_recommended_recipes(recommendation_dataframe)
#     if output is None:
#         return {"output":None}
#     else:
#         return {"output":output}
@app.post("/predict/", response_model=PredictionOut)
def update_item(prediction_input: PredictionIn):
    try:
        print("Received input:", prediction_input)
        params_dict = prediction_input.params.dict() if prediction_input.params else {}
        recommendation_dataframe = recommend(
            dataset,
            prediction_input.nutrition_input,
            prediction_input.ingredients,
            params_dict
        )
        output = output_recommended_recipes(recommendation_dataframe)
        return {"output": output if output else None}
    except Exception as e:
        print("Error during prediction:", e)
        return {"output": None}


