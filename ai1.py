import os
import subprocess
import sys
import tempfile

from dotenv import load_dotenv
from openai import OpenAI


class AICodeAgent:
    def __init__(self, llm_call):
        self.llm_call = llm_call

    def plan(self, task: str) -> str:
        prompt = f"""
You are an expert software engineer.
Create a concise step-by-step plan for this programming task.
import os
Task: {task}

Rules:
- Return only the plan (no markdown code fences).
- Keep it to 5-12 steps.
""".strip()
        return self.llm_call(prompt).strip()

    def write_code(self, task: str, plan: str, previous_error: str | None = None) -> str:
        previous_error = previous_error or "None"
        prompt = f"""
You are an expert software engineer.

Task:
{task}

Plan:
{plan}

Previous error (from last run):
{previous_error}

Write a complete, runnable Python program that satisfies the task.

Hard rules:
- Return ONLY Python source code.
- Do NOT include markdown fences (```), explanations, or comments outside the code.
- The program must run without external files (unless the task explicitly requires them).
""".strip()
        return self.llm_call(prompt).strip()

    def execute(self, code: str) -> dict:
        with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, encoding="utf-8") as f:
            f.write(code)
            filename = f.name

        try:
            result = subprocess.run(
                [sys.executable, filename],
                capture_output=True,
                text=True,
                timeout=60,
            )
            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode,
            }
        finally:
            try:
                os.unlink(filename)
            except OSError:
                pass

    def solve(self, task: str, max_attempts: int = 3) -> dict:
        plan = self.plan(task)

        print("PLAN:")
        print(plan)
        print("-" * 50)

        error: str | None = None
        last_code: str | None = None

        for attempt in range(1, max_attempts + 1):
            print(f"Attempt {attempt}/{max_attempts}")

            code = self.write_code(task, plan, error)
            last_code = code

            result = self.execute(code)
            if result["success"]:
                return {
                    "success": True,
                    "code": code,
                    "output": result["stdout"],
                }

            error = result["stderr"]
            print("Error:")
            print(error)
            print("-" * 50)

        return {
            "success": False,
            "code": last_code,
            "error": error,
        }


def make_openrouter_llm_call():
    # Load env vars from .env if present; fall back to ai2.env used by this repo.
    load_dotenv(".env")
    load_dotenv("ai2.env")

    api_key = os.getenv("OPENROUTER_API_KEY")



    if not api_key:
        raise RuntimeError("Missing OPENROUTER_API_KEY in environment/.env")


    client = OpenAI(
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1",
    )

    def llm_call(prompt: str) -> str:
        resp = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        return resp.choices[0].message.content or ""

    return llm_call


if __name__ == "__main__":
    agent = AICodeAgent(make_openrouter_llm_call())
    task = "Write a Python program that prints hello world"
    result = agent.solve(task)
    print(result)

