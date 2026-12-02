
# Call-Me-Maybe General notes

### Function Calling

>  Function calling allows your LLM to interact with your code and external systems in a structured way. 

>Instead of generating text responses. LLMs can understand when to call specific functions and provide the necessary parameters to execute real-world actions. 

## The Generation Pipeline

> The LLM generation process follows these steps

`
Prompt -> Tokenization -> Input IDs -> LLM Processing -> Logits -> Token Selection
`

**IMPORTANT:** *This process repeats token-by-token. Each generated token is added to the prompt and steps 2-6 repeat until the complete response is generated.* 


1. **Prompt** (normal input/instructions given to LLM): 
2. **Tokenization**: Text is broken down into subword units (tokens). 
   a. Tokenisation includes: 
		
		1. Leading spaces, 
		
		2. Handles punctuation, 
		
		3. Splits words into smaller components using algorithms such as BPE or SentencePiece. 			

		Example: ["What", "Gis", "Gthe", "Gsum", "Gof", "G2", "Gand", "G3", "?"]
		
		note: the symbol G indicates a preceding space; real tokenisation preserves such details. 

3. **Input IDs**: Tokens are converted to numerical IDs the model understands. 

	Illustrative Example: 

	`[892, 318, 262, 4771, 286, 16, 290, 17, 30]`

4. **LLM Processing**: Neural Netowrk then processes the tokenized numbers.
 
5. **Logits**: The model inputs probability scores for each possible next token.

6. **Token Selection*: The next token is selected based on the Logits Probability. usually the token with the highest score. At this point, **Contrained decoding** can be applied to restrict the token choices and ensures a specific structure. such as 100% valid JSON. 


## 



