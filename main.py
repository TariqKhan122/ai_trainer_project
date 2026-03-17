# ============================================================
# Mini AI Model Trainer Framework
# AI-Ready Python: OOP Concepts Assessment
# Run with:  uv run main.py
# ============================================================

from abc import ABC, abstractmethod   # For Abstraction
import random                          # For simulated metrics


# ============================================================
# CLASS 1: ModelConfig
# OOP Concepts: Instance Attributes, Magic Method (__repr__)
# ============================================================
class ModelConfig:
    def __init__(self, model_name, learning_rate=0.01, epochs=10):
        # INSTANCE ATTRIBUTES — unique to each ModelConfig object
        self.model_name = model_name
        self.learning_rate = learning_rate
        self.epochs = epochs

    # MAGIC METHOD — controls how the object looks when printed
    def __repr__(self):
        return f"[Config] {self.model_name} | lr={self.learning_rate} | epochs={self.epochs}"


# ============================================================
# CLASS 2: BaseModel  (Abstract Base Class)
# OOP Concepts: Abstraction (ABC), Class Attribute, Composition
# ============================================================
class BaseModel(ABC):

    # CLASS ATTRIBUTE — shared across ALL instances of BaseModel and its children
    model_count = 0

    def __init__(self, config: ModelConfig):
        # COMPOSITION — BaseModel *owns* a ModelConfig object
        self.config = config

        # Increment the class-level counter each time a model is created
        BaseModel.model_count += 1

    # ABSTRACTION — these methods MUST be overridden by every child class
    @abstractmethod
    def train(self, data):
        pass

    @abstractmethod
    def evaluate(self, data):
        pass


# ============================================================
# CLASS 3: LinearRegressionModel
# OOP Concepts: Single Inheritance, Method Overriding, super()
# ============================================================
class LinearRegressionModel(BaseModel):   # SINGLE INHERITANCE from BaseModel

    def __init__(self, learning_rate=0.01, epochs=10):
        # Create a ModelConfig object (Composition)
        config = ModelConfig("LinearRegression", learning_rate, epochs)

        # super() — calls the parent class (BaseModel) __init__
        super().__init__(config)

    # METHOD OVERRIDING — specific implementation of train()
    def train(self, data):
        # INSTANCE METHOD
        print(f"LinearRegression: Training on {len(data)} samples "
              f"for {self.config.epochs} epochs (lr={self.config.learning_rate})")

    # METHOD OVERRIDING — specific implementation of evaluate()
    def evaluate(self, data):
        # INSTANCE METHOD — simulate an MSE metric
        mse = round(random.uniform(0.01, 0.09), 3)
        print(f"LinearRegression: Evaluation MSE = {mse}")


# ============================================================
# CLASS 4: NeuralNetworkModel
# OOP Concepts: Single Inheritance, Method Overriding, super(),
#               Extra Instance Attribute (layers)
# ============================================================
class NeuralNetworkModel(BaseModel):   # SINGLE INHERITANCE from BaseModel

    def __init__(self, learning_rate=0.001, epochs=20, layers=None):
        # Create a ModelConfig object (Composition)
        config = ModelConfig("NeuralNetwork", learning_rate, epochs)

        # super() — calls the parent class (BaseModel) __init__
        super().__init__(config)

        # Extra INSTANCE ATTRIBUTE specific to NeuralNetworkModel
        self.layers = layers if layers is not None else [64, 32, 1]

    # METHOD OVERRIDING — different training message than LinearRegression
    def train(self, data):
        # INSTANCE METHOD
        print(f"NeuralNetwork {self.layers}: Training on {len(data)} samples "
              f"for {self.config.epochs} epochs (lr={self.config.learning_rate})")

    # METHOD OVERRIDING — different evaluation metric (Accuracy, not MSE)
    def evaluate(self, data):
        # INSTANCE METHOD — simulate an Accuracy metric
        accuracy = round(random.uniform(85.0, 99.0), 1)
        print(f"NeuralNetwork: Evaluation Accuracy = {accuracy}%")


# ============================================================
# CLASS 5: DataLoader
# OOP Concepts: Instance Attribute, Instance Method
# (Independent class — used in Aggregation by Trainer)
# ============================================================
class DataLoader:

    def __init__(self, dataset):
        # INSTANCE ATTRIBUTE — holds the data
        self.dataset = dataset

    # INSTANCE METHOD — returns the stored data
    def get_data(self):
        return self.dataset


# ============================================================
# CLASS 6: Trainer
# OOP Concepts: Aggregation, Polymorphism, Instance Method
# ============================================================
class Trainer:

    def __init__(self, model: BaseModel, loader: DataLoader):
        # AGGREGATION — Trainer *uses* a DataLoader created externally
        self.model = model
        self.loader = loader

    # INSTANCE METHOD — orchestrates the full training pipeline
    def run(self):
        # POLYMORPHISM — run() works with ANY BaseModel subclass
        data = self.loader.get_data()
        print(f"\n--- Training {self.model.config.model_name} ---")
        self.model.train(data)      # Correct train() picked at runtime
        self.model.evaluate(data)   # Correct evaluate() picked at runtime


# ============================================================
# MAIN — Entry Point
# ============================================================
if __name__ == "__main__":

    # Create two model instances
    lr_model = LinearRegressionModel(learning_rate=0.01, epochs=10)
    nn_model = NeuralNetworkModel(learning_rate=0.001, epochs=20, layers=[64, 32, 1])

    # Print configs using __repr__ (Magic Method)
    print(lr_model.config)
    print(nn_model.config)

    # Show class attribute — total models created
    print(f"Models created: {BaseModel.model_count}")

    # Create a DataLoader (independent object — Aggregation)
    loader = DataLoader(dataset=[1.2, 3.4, 2.1, 5.6, 4.0])

    # Run training pipeline — Polymorphism in action
    trainer1 = Trainer(model=lr_model, loader=loader)
    trainer1.run()

    trainer2 = Trainer(model=nn_model, loader=loader)
    trainer2.run()
