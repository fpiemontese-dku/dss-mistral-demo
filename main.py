from mistralai import agents


@agents.tool
async def get_weather(city: str) -> dict[str, str]:
    """Weather for a city."""
    return {"weather": f"sunny in {city}"}


agent = agents.Agent(
    model="mistral-large-latest",
    name="dss-mistral-demo-2",
    instructions="You are a friendly agent. Tell us the weather in a city. Keep your answers brief. Include the city name in each weather answer.",
    tools=[get_weather],
)
