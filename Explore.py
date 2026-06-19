from Groq import generate_response
import time


def temperature_prompt_activity():
    print("=" * 70)
    print("Advanced Prompt Engineering:Temperature + instructions")
    print("=" * 70)

    print("\nPart 1:Temperature Exploration")
    base = input("Enter A creative Prompt: ").strip()
    for t, label in [
        (0.1, "LOW (0.1) - Deterministic"),
        (0.5, "MEDIUM (0.5) - Balanced"),
        (0.9, "HIGH (0.9) - Creative"),
    ]:
        print(f"\n--{label}----")
        print(generate_response(base, temperature=t, max_tokens=512))
        time.sleep(1)

    print("Part 2: instruction Based Prompt")
    topic = input("Choose a topic(e.g,climate change,space exploration):").strip()
    prompts = [
        f"Summarize key facts about {topic} in 3-4 sentences.",
        f"Explain {topic} as if I'm a 10-year-old child.",
        f"Write a pro/con list about {topic}.",
        f"Create a fictional news headline from 2050 about {topic}.",
    ]
    for i, p in enumerate(prompts, 1):
        print(f"\nPart 3:Your Own Instruction Prompt")
        custom = input("Enter Your Instruction Based Prompt: ").strip()
    try:
        temp = float(input("Set temperature to (0.1 to 0.3)")).strip()
        if not (0.1 <= temp <= 1.0):
            raise ValueError
    except ValueError:
        print("Invalid temperature.Using 0.7u")
        temp = 0.7
    print(f"\n Your Prompt @ Temp {temp}")
    print(generate_response(custom, temperature=temp, max_tokens=512))
    print("\nREFLECTION:")
    print("1) What changed when prompts became more specific?")
    print("2) What improved when context was added?")
    print("3) Which prompt felt most useful and why?")
    print("\nCHALLENGE: Create a prompt chain:")
    print(
    "Generate content → rewrite with constraints → create a sequel (try different temps).")
def pseudo_stream(text,delay=0.013):
    for ch in text:
        print(ch,end="",flush=True)
        time.sleep(delay)
    print()
def bonus_stream():
    choice = input("\nBonus:Streaming-like output (y/n):").lower().strip()
    if choice == "y":
        p = input("Enter A prompt").strip()
        out = generate_response(p,temperature=0.7,max_tokens=512)
        print("\n Streaming like Response (not real streaming):")
        pseudo_stream(out)
if __name__ == "__main__":
    temperature_prompt_activity()
    bonus_stream()