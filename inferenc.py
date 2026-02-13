from llama_cpp import Llama

# Update paths!
base_model_path = "Llama-3.2-3B.F16.gguf"
lora_path = "Llama-3.2-3B-ascii-cats-lora.gguf"

llm = Llama(
    model_path=base_model_path,
    lora_path=lora_path,
    verbose=True,
    n_ctx=128
)

prompt = """
Generate ascii art that matches the following description.

### description:
cat stretching on a mat

### ascii visualization:
"""

output = llm.create_completion(
    prompt,
    max_tokens=200,
    temperature=1.2,
    top_p=0.95
)
print(output['choices'][0]['text'])
