-------------------------------------------------------------------------------------------------------------
In the project called Call-Me-Maybe, we will createa a function calling tool that translates natrual language prompts into structured function calls. Given a questions like 

" What is the sum of 40 and 2?" 

function name:	fn_add_numbers
Argument:		{"a": 40.0, "b": 2,0}

The implementation MUST use Constrained Decoding to guarantee 100% valid JSON output. 

-------------------------------------------------------------------------------------------------------------

## Topics to Learn 

1. Importing and using AI API.
	a. How do i use QWEN API to call and use the AI model in my program?

2. Function Calling
	a. how does LLM's interact with external systems, execute code
	b. how does LLMs break complex tasks into steps.(chain operation)
	c. Structured output in form of JSON, XML or other. 
	d. structured data from unstructured text.

3. Constrained Decoding 
	a. How to make reliability of small models higher using above def?

4. JSON Error Handling. 




## Open Questions

1. What exactly is a JSON file & what is it's functionalities?
2. What benefits can i get form returning the vovabulary file between the token IDS adn token? 					(LLM interaction 1.b)
3. What is a tensor? (LLM interaciton 1.c) 
4. How does the model's tokenisation work and how cna I manipulate it? (LLM interaction 1.c)
5. How do you identify which tokens would maintain both a valid JSON structure & compliance with expected schema? 
6. How do you set logits for invalid tokens? (to negative innfinity)
7. How to use JSON Vocab to map between tokens and string representations and how to validate token generation step? 
8. How does one Validate JSON accuracy? 
9. What is dependencies and how to manage them?
10. 