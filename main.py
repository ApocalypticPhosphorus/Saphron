

def add_rule():
    pass

def get_form(form):
    pass

def add_attribute(thing_name, attribute):
    if not thing_name in knowledge:
        add_thing(thing_name)
    knowledge["things"][thing_name].append(attribute)

def add_thing(thing_name):
    knowledge["things"][thing_name] = []

knowledge = {
    #every word the model knows, including definitions and attributes
    "things":{
        "is": {"form of": "be"},
        "be": {"function": "define"}
    },
    #everything the model can do, mainly modifying the knowledge base or other special rules
    "rules":{
        "define": add_attribute,
        "form of": get_form
    }
}

input = "chicago be a city."

sentences = input.split(".")
for sentence in sentences:
    words = sentence.split()
    for i, word in enumerate(words):
        print(word)
        data = knowledge["things"].get(word)
        if data:
            rule = data.get("call rule")
            if rule:
                before = " ".join(words[:i])      # everything before index i
                after = " ".join(words[i+1:])     # everything after index i
                print(before)
                print(after)
                knowledge["rules"][rule](before, after)
            

print(knowledge)