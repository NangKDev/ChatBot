# Chatbot (using Hugging Face `transformers` and PyTorch)

A Python chatbot script built while following along the course "Create Your Own ChatGPT-like Website with Open Source LLMs" by IBM Cognitive Class. The original tutorial has been modified slightly. 

## Requirements

- Python 3.9+
- `torch`
- `transformers`

```bash
pip install torch transformers
```

## Note

- User may experience stuttering outputs if the initial input is short, due to the use of Blenderbot. Example: Hi. Recommend starting with longer inputs. Example: How is everything going today?
- This chatbot is capable of short basic conversations, built for a question input and an appropriate output only.

