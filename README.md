# DecodeLabs AI Internship - Project 1: Rule-Based AI Chatbot

This repository contains the official Week 1 assignment for the DecodeLabs Artificial Intelligence Internship track. The objective of this project is to implement a robust, continuous logic framework utilizing structured programmatic decision-making.

## 🛠️ Key Architectural Components
- **The Infinite Loop:** Operates continuously inside a stable `while True` logic cycle until an explicit command breaks execution.
- **Input Sanitization:** Automatically processes input text via `.lower()` and `.strip()` string formatting rules to negate white-space and casing anomalies.
- **Constant-Time O(1) Knowledge Base:** Moves away from complex, unoptimized nested conditional ladders by adopting a native Python dictionary lookup system.
- **Fallback Guardrails:** Protects execution safety by executing an atomic `.get()` call to smoothly catch unrecognized commands and print structural prompts.

## 🚀 Execution Guide
To launch and test the chatbot interface on your local terminal environment:

1. Clone or download this project workspace repository to your machine.
2. Open your terminal screen inside this folder path.
3. Execute the core program runtime using the following command:
   ```bash
   python chatbot.py
