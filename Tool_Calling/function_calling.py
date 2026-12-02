from huggingface_hub import InferenceClient


client = InferenceClient(
    "https://huggingface.co/docs/hugs/en/guides/function-calling")
messages = [
    {
        "role": "system",
        "content": "Don't make assumptions about values. Ask for clarification if needed."
    },
    {
        "role": "user",
        "content": "what's the weather like the next 3 day in San franciso, CA?"
    },
]

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_n_day_weather_forecast",
            "description": "Get an N-day weather forecast",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city and state, e.g. San Francisco, CA",
                    },
                    "format": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "The temperature unit to use",
                    },
                    "num_days": {
                        "type": "integer",
                        "description": "The number of days to forecast",
                    },
                },
                "required": ["location", "format", "num_days"],
            },
        },
    }
]

response = client.chat_completion(
    messages=messages,
    tools=tools,
    tool_choice="auto",
    max_tokens=500,
)

print(response.choices[0].message.tool_calls[0].function)