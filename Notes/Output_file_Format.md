# Output File Formatting 

> The program must output a single JSON file `data/output/fuction_calls.json` including:

```JSON
"prompt"(string): "Do this and that please LLM papi",

"name" (string): {	// A string identifying the task, tool or text input
	"type": "string" or "integer",
	"description": "what would the AI look for concretley?"
},

"parameters": 	// Nested Objexts holding configuration settings
	{
		"name": "Alice",
		"max_tokens": 150,
		"temperature": 0.7,
		"include_keywords": true,
		"tone": "professional" 
	}	

```

## JSON Schema (Type Defintion)

> Used when defining rules, validiting inputs, or registering functions/tools with AI API:

```JSON
{
	"type": "Object",
	"properties":{
		"name": {"type": "string"},
		"prompt": {"type": "string"},
		"parameters":{
			"type": "object",
			"properties":{
				"temperature": {"type": "number"},
				"max_tokens": {"type": "integer"},
			},
			"required": ["temperature"]
		}
	},
	"required": ["name", "prompt"]
}

/*

---- Curly brackets {} = Objects(Key-Value Pairs)

"parameter" is an object becuase each setting needs a label ("temp", "max_tokens") so the system knows what each value means.

---- Square Brackets [] = Arrays (Ordered Lists)

[] define an array list of individual keys. 
Contains standalone values (strings, numbers, whole objects)

Look at it as a list of checklist of field names. 



*/



```