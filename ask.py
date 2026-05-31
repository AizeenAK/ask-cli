import sys
import subprocess
import os

def ask(question):
    prompt = f"Answer in maximum 2 lines, be direct: {question}"
    
    env = os.environ.copy()
    env["OLLAMA_LLM_LIBRARY"] = "cpu"
    env["CUDA_VISIBLE_DEVICES"] = ""
    env["OLLAMA_NUM_GPU"] = "0"
    
    result = subprocess.run(
        ["ollama", "run", "tinyllama", prompt],
        capture_output=True,
        text=True,
        env=env,
        timeout=30
    )
    
    if result.stdout.strip():
        lines = result.stdout.strip().splitlines()
        print("\n".join(lines[:4]))
    else:
        print("Error:", result.stderr.strip())

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: ask "your question here"')
    else:
        question = " ".join(sys.argv[1:])
        ask(question)