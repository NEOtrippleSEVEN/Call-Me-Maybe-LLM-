## LLM Interaction

1. in the LLM SDK package there is a wrapper class `Small_LLM_Model` that can be used to interact with the LLM
   
   ```PY
   	a. get_logits_from_input_ids(input_ids: List[int])->List[float]:
		" Takes a list of token IDs and returns the logits produced by the LLM "
	b. get_path_to_vocab_file()->str: 
		" Returns the path to vocabulary file containing the correspondence between token IDs and tokens "
	c. encode(text: str)-> Tensor:
		" Encodes a text string into a tensor token IDs using the model's tokenizer "		 
	d. decode(token_ids: List[int])->str  "optional"
		" Optionally decodes a list of token IDs back into a text string. "
   ```
