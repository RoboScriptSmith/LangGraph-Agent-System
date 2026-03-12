"""CLI entrypoint for running multi-agent LangGraph queries."""

import argparse
import json
from src.langgraph_agents.service import LangGraphAgentService


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="LangGraph Agent System CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list-tools", help="List available agent tools")
    run_p = sub.add_parser("run", help="Run a query through the agent graph")
    run_p.add_argument("--query", required=True)
    run_p.add_argument("--thread-id", default=None)

    args = parser.parse_args(argv)
    svc = LangGraphAgentService()
    if args.command == "list-tools":
        print(json.dumps(svc.tools.list_tools(), indent=2))
        return 0
    out = svc.run(args.query, thread_id=args.thread_id)
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
