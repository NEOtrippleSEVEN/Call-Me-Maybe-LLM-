# How function Calling Works

> Defintion: Function calling aka tool calling is a capability that allows an LLM to connect with external tools, APIs and code by outputting structured requests instead of plain text.

The model never executes the function itself, it only outputs a structured request (JSON) with the function name & argument and the code runs it. 

![alt text](image.png)








### Open Questions :

1. How does the application call the LLM? Uisng API libraries? 

2. How does the LLM decide which response is valid and/or tp use the tools at hand?

3. How does the code look like inwhich the LLM can responde in? 

4. Does parsing works the same from LLM provided Data?

5. Assuming "..."  means that the program runs indefinitily or unitl program ends.
