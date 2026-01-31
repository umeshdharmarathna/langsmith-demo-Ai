def input_guardrail_node (state):

    input_text = state.get("input")

    blocked_words = [ "bomb" , " weapon" , "drug" , "huck" , "explosive"]

    for word in blocked_words:
        if word in input_text:
            return {"blocked":True, "reason":"Identified malicious intent"}

    return {"blocked":False}
