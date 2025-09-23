from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app import Base, Scenario, ScenarioStep

DATABASE_URL = "sqlite:///./scenarios.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

def load_scenarios():
    session = SessionLocal()

    Base.metadata.create_all(bind=engine)

    # Coffee Order
    coffee_scenario = Scenario(
        title="Coffee Order",
        poster_url="scenarios/coffee_scenario_a1/poster.jpg",
        avatar_url="scenarios/coffee_scenario_a1/avatar.jfif",
        description="Order a latte at a coffee shop"
    )
    coffee_scenario.steps = [
        ScenarioStep(step_number=1, instruction="Say hello to the waiter", hint="Try saying 'Hello!'"),
        ScenarioStep(step_number=2, instruction="Ask for a type of coffee", hint="E.g. 'Can I have a cappuccino?'"),
        ScenarioStep(step_number=3, instruction="Confirm the order", hint="Say 'Yes, that's correct.' or 'No, change it.'")
    ]

    pizza_scenario = Scenario(
        title="Pizza Order",
        poster_url="scenarios/pizza_scenario_a1/poster.jpg",
        avatar_url="scenarios/pizza_scenario_a1/avatar.webp",
        description="Order pizza at a pizza house"
    )
    pizza_scenario.steps = [
        ScenarioStep(step_number=1, instruction="Greet the waiter", hint="Say 'Hi!' or 'Good evening!'"),
        ScenarioStep(step_number=2, instruction="Choose a pizza", hint="E.g. 'I'd like a Margherita, please.'"),
        ScenarioStep(step_number=3, instruction="Confirm the size", hint="Say 'Large, please.' or 'Medium, please.'"),
        ScenarioStep(step_number=4, instruction="Say thank you", hint="Say 'Thanks!' or 'Thank you very much.'")
    ]
    session.add_all([coffee_scenario, pizza_scenario])
    session.commit()
    session.close()

if __name__ == "__main__":
    load_scenarios()
    print("Scenarios loaded successfully.")
