from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

model_name = "facebook/blenderbot-400M-distill"
# Load model (download on first run and reference local installation for consequent runs)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
model.generation_config.max_length = None
tokenizer = AutoTokenizer.from_pretrained(model_name)

conversation_history = []

print("Chatbot ready! Type 'quit' or 'exit' to stop.\n")

while True:

    # Create conversation history string

    user_history = [line for line in conversation_history if line.startswith("User: ")]
    history_string = "\n".join(user_history[-4:])

    # Get the input data from the user
    input_text = input("> ")
    if input_text.lower() in {"quit", "exit"}:
            print("Bye!")
            break 

    # Tokenize the input text and history
    inputs = tokenizer(history_string, input_text, return_tensors="pt", truncation = True)

    # Generate the response from the model
    outputs = model.generate(**inputs, max_new_tokens=40, min_new_tokens=5, no_repeat_ngram_size=3, repetition_penalty=1.7, do_sample=True, temperature=0.7, top_k=40, top_p=0.9,)

    # Decode the response
    response = tokenizer.decode(outputs[0], skip_special_tokens=True).strip()
    print(response)

    # Add interaction to conversation history
    conversation_history.append(f"User: {input_text}")
    conversation_history.append(f"Bot: {response}")