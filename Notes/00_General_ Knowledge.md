
> In this Markdown file, we are going to appraoch the project call-Me-maybe. The end-goal of this project is to translate natrual language prompts into reliable, schema-valid structured function calls using small LLM. 

#### Core Objectives:

1. Convert natural language user request into structured, machine-readable function calls. 

2. Guarantee Valid Structured Output in JSON.

3. Use Constrained decoding. guide token gen. step by step by e.g masking or filtering invalid tokens/logits. 

4. Understand LLM Mechanics 


# General Knowledge

# Understanding and Contraint decoding

> Language models generate text one token at a time, and each step produces a probability distribution (LOGITS) over all possible next token. 

Normally you would pick the highest prob. or smaple from the distribution. 

**Constrained Decoding** : Intervenes here by modifying the logits *before* token selection.

Here's how it works: 

1. The model produces logits (probabilities) for all possible tokens. 

2. You identify which tokens would maintain both a valid JSON structure and compliance with expected schema.  

3. You set logits for invalid tokens(those breaking the schema or structure) to negative infitity. 

4. You sample only from the remaining valid tokens. 


__IMPORTANT__: 

Constrained Decoding must not only ensure syntactically valid JSON but also enfforce a specific schema. 

For instance: 

If a field is contrained to a number in functions `__definition.json`, the decoder restricts token selection to values statisfying a float.   
Perserving both JSON validity and schema compliance. 

This guarantees that every generated token maintains both structural and semantic validity.

> The solution shoudln't rely on the model's spontaneously producing correct JSON from a prompt. Prompting a model with a function and hoping for structured output is not reliable!


> Think about how to use the vocabulary JSON file to map between tokens and their string representations. 


