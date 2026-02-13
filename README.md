# ASCII Cat Art Generator using Llama 3.2 3B & LoRA (GGUF)

Generate creative ASCII art of cats using a fine-tuned LLM (Llama-3.2-3B) and LoRA adapters — all locally on your computer with **llama-cpp-python**!

***

## **Features**

- Generate ASCII cat art based on prompts like `"cat stretching on a mat"`.
- Use a small, efficient local language model (3.2B parameters).
- Easily customize the type and style of ASCII cats!

***

## **Requirements**

- **Python 3.10+**
- **llama-cpp-python** ([Install instructions](https://github.com/abetlen/llama-cpp-python))
- **GGUF base model** and **GGUF LoRA adapter** files (see download links below).

***

## **Download the Models**

- **Base Model (GGUF):**  
  [Llama-3.2-3B.F16.gguf (pookie3000 on Hugging Face)](https://huggingface.co/pookie3000/Llama-3.2-3B-GGUF)
- **ASCII Art LoRA Adapter (GGUF):**  
  [Llama-3.2-3B-ascii-cats-lora.gguf](https://huggingface.co/52dodo25/Llama-3.2-3B-ascii-cats-10-ep-lora-gguf)
  *(If you fine-tuned your own LoRA, link/upload accordingly)*

***

## **Usage Instructions**

1. **Clone this repository and download the GGUF model files above.**
    - Place them in your project folder:
      ```
      ├─ Llama-3.2-3B.F16.gguf
      ├─ Llama-3.2-3B-ascii-cats-lora.gguf
      ├─ inference.py
      ```

2. **Install the required Python package:**
    ```
    pip install llama-cpp-python
    ```

3. **Run the inference script:**  
   Modify the prompt in `inference.py` to get different ASCII cat art!
   
4. **Customize your prompt for different ASCII cats:**
    - Change `"description: cat stretching on a mat"` to anything you like!
    - Example: `"description: playful kitten with a ball"`.

5. **See the ASCII art output directly in your terminal.**

***

## **Tips**

- You can adjust `temperature`, `top_p`, and `max_tokens` for more creative or controlled ASCII art.
- Try running the script in a loop for interactive ASCII generation.

***
<img width="412" height="167" alt="image" src="https://github.com/user-attachments/assets/d992344b-0b09-4d00-a797-e2f4fed3dab6" />
<img width="172" height="207" alt="image" src="https://github.com/user-attachments/assets/5ec3c4e2-6598-4358-8c2d-4f857a8071fa" />
<img width="299" height="168" alt="image" src="https://github.com/user-attachments/assets/d86caa53-55fa-40be-a457-cbc54ac2534d" />





