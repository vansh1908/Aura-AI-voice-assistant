memory = []

def store_interaction(query, response):
    memory.append((query, response))

def get_memory():
    return memory[-5:]