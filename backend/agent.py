import subprocess

def analyze_error(error, code_context):
    prompt = f"""
You are an AI debugging agent.

Error:
{error}

Code Context:
{code_context}

Tasks:
1. Root cause
2. Fix
3. Explanation
4. Confidence (0-100)
"""

    result = subprocess.run(
        "ollama run qwen2.5:3b",
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",      # ✅ FORCE UTF-8
        errors="ignore",       # ✅ IGNORE BAD BYTES
        shell=True
    )

    return result.stdout
