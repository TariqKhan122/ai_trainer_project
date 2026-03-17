# Mini AI Model Trainer Framework
**AI-Ready Python: OOP Concepts Assessment**
School of Artificial Intelligence (SAI)

---

## Project Structure

```
ai_trainer_project/
├── main.py           ← Full solution (all 6 classes + OOP concepts)
├── pyproject.toml    ← uv project config
└── README.md         ← This file
```

---

## How to Run

Make sure [uv](https://docs.astral.sh/uv/) is installed, then:

```bash
uv run main.py
```

That's it — uv automatically creates the virtual environment and runs the script.

---

## Expected Output

```
[Config] LinearRegression | lr=0.01 | epochs=10
[Config] NeuralNetwork | lr=0.001 | epochs=20
Models created: 2

--- Training LinearRegression ---
LinearRegression: Training on 5 samples for 10 epochs (lr=0.01)
LinearRegression: Evaluation MSE = 0.034

--- Training NeuralNetwork ---
NeuralNetwork [64, 32, 1]: Training on 5 samples for 20 epochs (lr=0.001)
NeuralNetwork: Evaluation Accuracy = 92.2%
```

---

## OOP Concepts Covered

| Concept              | Where in Code                                      |
|----------------------|----------------------------------------------------|
| Class Attribute      | `BaseModel.model_count = 0`                        |
| Instance Attributes  | `ModelConfig.__init__`, `self.layers` in NN model  |
| Abstraction (ABC)    | `BaseModel(ABC)` with `@abstractmethod`            |
| Single Inheritance   | `LinearRegressionModel(BaseModel)` etc.            |
| Method Overriding    | `train()` and `evaluate()` in each child class     |
| super()              | Both child `__init__` call `super().__init__()`    |
| Polymorphism         | `Trainer.run()` works with any BaseModel           |
| Composition          | `BaseModel` owns a `ModelConfig` internally        |
| Aggregation          | `Trainer` receives `DataLoader` from outside       |
| Magic Method         | `ModelConfig.__repr__()`                           |
| Instance Methods     | `train()`, `evaluate()`, `run()`, `get_data()`     |
