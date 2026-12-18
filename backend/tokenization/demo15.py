#demonstrate GPT-2 tokenization, token IDs and attention mask

from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("gpt2")

text = input("Enter a sentence to tokenize: ") or "what is artificial intelligence?"

#pt means pythorch tensor, np means numpy array, tf means tensorflow tensor
#special tokens means [CLS], [SEP], [PAD] etc. which are used to separate sentences or pad the sentences to make them of equal length
encoded_input = tokenizer(text, return_tensors="pt", add_special_tokens=True)

token_ids = encoded_input["input_ids"]

tokens = tokenizer.convert_ids_to_tokens(token_ids[0])

#value 1 indicates the actual token and value 0 indicates padding token
# 1 means actual token, we have to consider this during attention
# 0 means padding position [PAD], ignore it during attention.
attention_mask = encoded_input["attention_mask"]

print("original sentence: ", text)
print("no of tokens: ", len(token_ids[0]))
print("tokens: ", tokens)
print("token IDs: ", token_ids[0])
print("attention mask: ", attention_mask[0])

