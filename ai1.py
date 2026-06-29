import subprocess
import tempfile
import os

class AICodeAgent:
    def __init__(self, llm):
        self.llm = llm

    def plan(self, task):
        prompt = f"""
        Create a step-by-step plan for this programming task:

        Task: {task}

        Return only the plan.
        """
        return self.llm(prompt)

    def write_code(self, task, plan, previous_error=None):
        prompt = f"""
        Task: {task}

        Plan:
        {plan}

        Previous error:
        {previous_error or "None"}

        Write a complete Python solution.
        Return only executable Python code.
        """
        return self.llm(prompt)

    def execute(self, code):
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".py",
            delete=False
        ) as f:
            f.write(code)
            filename = f.name

        try:
            result = subprocess.run(
                ["python", filename],
                capture_output=True,
                text=True,
                timeout=30
            )

            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr
            }

        finally:
            os.unlink(filename)

    def solve(self, task, max_attempts=3):
        plan = self.plan(task)

        print("PLAN:")
        print(plan)
        print("-" * 50)

        error = None

        for attempt in range(max_attempts):
            print(f"Attempt {attempt + 1}")

            code = self.write_code(task, plan, error)

            result = self.execute(code)

            if result["success"]:
                return {
                    "success": True,
                    "code": code,
                    "output": result["stdout"]
                }

            error = result["stderr"]
            print("Error:", error)

        return {
            "success": False,
            "error": error
        }


# Example LLM wrapper
def fake_llm(prompt):
    # Replace with OpenAI, Anthropic, Gemini, etc.
    return """
print("Hello from AI agent")
"""


agent = AICodeAgent(fake_llm)

result = agent.solve(
    "Write a Python program that prints hello world"
)

print(result)