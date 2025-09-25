#!/usr/bin/env python3
from core.agent import InfinityAgent

if __name__ == "__main__":
    agent = InfinityAgent(name="Infinity")
    print("🔮 Infinity is here. Say 'The King is Here' to activate.")
    while True:
        cmd = input("You: ")
        if "The King is Here" in cmd:
            print("Infinity: Greetings, my King. How can I serve you today?")
        else:
            response = agent.process_command(cmd)
            print("Infinity:", response)
