from typing import Literal
import fastapi
from fastapi.responses import FileResponse
import pydantic
import torch
import torch.nn as nn


# Define the input data model using Pydantic
class InputData(pydantic.BaseModel):
    age: int
    bmi: float
    children: int
    smoker: bool
    sex: Literal["male", "female"]
    region: Literal["northeast", "northwest", "southeast", "southwest"]

# Copied model definition from jupyter notebook
class MLP(nn.Module):
    def __init__(self):
        super(MLP, self).__init__()
        self.network = nn.Sequential(
            nn.Linear(in_features = 9, out_features = 16),
            nn.ReLU(),
            nn.Linear(in_features = 16, out_features = 8),
            nn.ReLU(),
            nn.Linear(in_features = 8, out_features = 1)
        )

    def forward(self, x):
        return self.network(x)


# Clean and encode new data point for prediction
def _preprocess_input(input_data: InputData) -> torch.Tensor:
    processed_data = [
        input_data.age,
        input_data.bmi,
        input_data.children,
        1.0 if input_data.smoker else 0.0,
        1.0 if input_data.sex == "male" else 0.0,
        1.0 if input_data.region == "northeast" else 0.0,
        1.0 if input_data.region == "northwest" else 0.0,
        1.0 if input_data.region == "southeast" else 0.0,
        1.0 if input_data.region == "southwest" else 0.0
    ]
    return torch.tensor([processed_data], dtype=torch.float32)


def _predict(processed_data: torch.Tensor) -> float:
    with torch.no_grad():
        prediction = model(processed_data)

    return prediction.item()

#STARTUP
# Load the pre-trained model
model = MLP()
model.load_state_dict(torch.load("model.pth", map_location=torch.device("cpu"), weights_only=True))
model.eval()

app = fastapi.FastAPI()


# Main prediction endpoint
@app.post("/predict")
def predict(input_data: InputData):
    # Predict based on given data
    processed_data = _preprocess_input(input_data)
    base_prediction = _predict(processed_data)

    # Create the what-if scenarios
    smoker_input = input_data.model_copy(update={"smoker": not input_data.smoker})
    bmi_input = input_data.model_copy(update={"bmi": max(0.0, input_data.bmi - 5)})
    age_input = input_data.model_copy(update={"age": input_data.age + 10})

    smoker_cost = float(_predict(_preprocess_input(smoker_input)))
    bmi_cost = float(_predict(_preprocess_input(bmi_input)))
    age_cost = float(_predict(_preprocess_input(age_input)))

    # Return and send back JSON
    return {"prediction": base_prediction,
            "comparisons": {
                "smoking_status": {
                  "cost": smoker_cost,
                  "difference": smoker_cost - base_prediction,
                },
                "lower_bmi": {
                    "cost": bmi_cost, 
                    "difference": bmi_cost - base_prediction
                },
                "older_age": {
                    "cost": age_cost, 
                    "difference": age_cost - base_prediction
                },
            },
    }

# Serve HTML file
@app.get("/")
def serve_html():
  return FileResponse("index.html")

# Serve CSS file
@app.get("/style.css")
def style():
    return FileResponse("style.css")

# Serve JS file
@app.get("/script.js")
def script():
  return FileResponse("script.js")

# start uvicorn server through simple run command
def main():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()