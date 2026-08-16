print("===================================")
print("       AI PROMPT ASSISTANT")
print("===================================")

print("\nChoose a category:")
print("1. Coding")
print("2. Research")
print("3. Productivity")
print("4. Study")

choice = input("\nEnter your choice (1-4): ")

prompts = {
    "1": [
        "Explain Python programming to a beginner with simple examples.",
        "Find and explain the errors in this Python code: [paste code].",
        "Create a simple Python project and explain each step."
    ],
    "2": [
        "Give me important points about [topic] for a school project.",
        "Explain [topic] in simple language with examples.",
        "Help me find the main facts and key points about [topic]."
    ],
    "3": [
        "Create a simple daily study schedule for me.",
        "Help me organize my tasks according to priority.",
        "Give me five ways to improve my productivity."
    ],
    "4": [
        "Explain [topic] in simple language.",
        "Create five quiz questions about [topic] with answers.",
        "Summarize [topic] into easy-to-learn points."
    ]
}

if choice in prompts:
    print("\n===== Suggested AI Prompts =====")

    for number, prompt in enumerate(prompts[choice], 1):
        print(f"{number}. {prompt}")

    print("\nYou can copy any prompt and use it in ChatGPT, Gemini,")
    print("or Microsoft Copilot.")
else:
    print("\nInvalid choice. Please select a number from 1 to 4.")

print("\n===================================")
print("Thank you for using AI Prompt Assistant!")
print("===================================")
