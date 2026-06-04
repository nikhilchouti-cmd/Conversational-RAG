import math
import json

def calculate(expression: str) -> str:
    """Evaluates a mathematical expression string. Use this when the user asks for math calculations.
    
    Args:
        expression: The math expression to evaluate, e.g., '2 + 2' or 'sqrt(16) * 3'
    """
    allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
    try:
        # Evaluate safely by restricting global and local access
        result = eval(expression, {"__builtins__": None}, allowed_names)
        return json.dumps({"result": float(result)})
    except Exception as e:
        return json.dumps({"error": f"Failed to evaluate expression. {str(e)}"})
