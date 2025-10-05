"""Entry point for UX Agents project (placeholder)
"""

from agents.goal_agent import define_goals
from agents.method_agent import choose_methods
from agents.report_agent import generate_report


def main():
    goals = define_goals()
    methods = choose_methods(goals)
    report = generate_report({"goals": goals, "methods": methods})
    print(report)


if __name__ == "__main__":
    main()
