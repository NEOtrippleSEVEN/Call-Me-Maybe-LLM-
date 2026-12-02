import json
import re
import torch 
from transformers import AutoModelForCausalLM, AutoTokenizer


# 1. Define local python tool(s) with clear docstrings & type hints:

def get_current_weather(location:str, unit: str = "celsius") -> str:
	"""
	Get the current weather for a given location.
	
	Args:
		Location: City & country, e,g Wolfsburg, Germany
		unit: The temperature unit, either 'celsius; or 'fahrenheit'
	"""
	# Mock Data for example
	return json.dumps({"location": location, "temperature": "8", "unit": unit, "condition": "cloudy"})

tools = [get_current_weather]
tool_map = {"get_current_weather": get_current_weather}

# 2. Load the LLM model & tokenizer

model_name = "Qwen/Qwen2.5-7B-Instruct" # Qwen 3 also possible 
tokenizer = AutoTokenizer.from_pretrained (
	model_name,
	torch_dtype="auto",
	device_map="auto"
	)


# 3. Initialize conversation & apply the chat template with tools

messages = [

	{"role": "system", "content": "You are a helpful assistant."},
	{"role": "user", "content": "What is the weather like in Wolfsburg right now?"}
]

text = tokenizer.apply_chat_template(
	messages,
	tools=tools,
	tokenizer = False,
	add_generation_prompts = True
)

# 4. Generate the model's initial response (Should trigger a tool call)
inputs = tokenizer([text], return_tensors="pt").to(model_name.device)
generated_ids = model_name.generate(**inputs, max_new_tokens = 512)
response = tokenizer.decode(generated_ids[0][len(inputs.input_ids[0]):], skip_special_tokens = True)

print("Model Output:\n", response)

# 5. Parse the <tool_call> tag and execute the python function
tool_call_match = re.search(r"<tool_call>\s(\{.*?\})\s*</tool_call>", response, re.DOTALL)

if tool_call_match:
	tool_data = json.loads(tool_call_match.group(1))
	func_name = tool_data["name"]
	func_args = tool_data["arguments"]

	# Append the assitant's tool call request to message history 
	messages.append({
		"role": "assitant",
		"tool_calls": [{"type": "function", "function": tool_data}]
	})

	# Run the local function & append the result with role="tool"
	if func_name in tool_map:
		result = tool_map[func_name](**func_args)
		messages.append({
			"role": "tool",
			"name": func_name,
			"content": result
		})

	# 6. Send the updated history back to QWen to generate the final Natrual answer
	final_text = tokenizer.apply