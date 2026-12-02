## Input Files 
The solution will process two input files locates in the directory `data/input/`:  

1. **function_calling_tests.json**
	a. Contains JSON array of natural language prompts that my system must process.

Example: 
```JSON
[
	{
		"prompt": "what is the sum of 2 and 3?"
	}.
	{
		"prompt": "What is the sum of 356 and 345?"
	},
	{
		"prompt": "Greet shrek"
	},
	{
		"prompt": "Greet John"
	},
	{
		"prompt": "Reverse the string 'hello'"
	},
	...
]

```
2. **functions_definitions.json**
	a. contains the available function your system can call:
		1. Function Names
		2. Argument names & types
		3. Return Types
		4. Descriptions

Example:
```JSON
[
	{
		"name": "fn_add_numbers",
		"description": "Add two numbers together and return their sum",
		"parameters":{
			"a":{
				"type": "number"
			},
			"b":{
				"type": "number"
			},
			"returns":{
				"type": "number"
			}
		},
	}
	{
		"name": "fn_greet",
		"description": "Generate a greetin message for a person by name",
		"parameters":{
			"name": {
				"type": "string"
			}
		},
		"returns": {
				"type": "string"
			}
	},
	{
		"name": "fn_reverse_string",
		"description": "Reverse a string and return the reversed result.",
		"parameters": {
			"s": {
				"type": "string"
			}
		},
		"returns":{
			"type": "string"
		}
	},
	...
]
```
> The above code is merely an example of how the JSON files would look like. The original files are expected to have fluent error handling and different prompts fitting the context of the project.
