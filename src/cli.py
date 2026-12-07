"""
Command-line interface for the NexusFlow RAG system.

Usage:
  python src/cli.py "Your question here"
  python src/cli.py --interactive
"""
from pathlib import Path
import sys
import argparse

sys.path.insert(0, str(Path(__file__).resolve().parent))

from rag_chain import run_rag


def main():
    parser = argparse.ArgumentParser(description="NexusFlow Local RAG CLI")
    parser.add_argument("query", nargs="?", help="Question to ask")
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="Run in interactive REPL mode",
    )
    args = parser.parse_args()

    if args.interactive:
        print("NexusFlow RAG — Type 'exit' or 'quit' to leave.\n")
        while True:
            try:
                q = input("Question: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nGoodbye!")
                break
            if q.lower() in ("exit", "quit"):
                print("Goodbye!")
                break
            if not q:
                continue
            result = run_rag(q)
            print(f"\nAnswer: {result['answer']}")
            print("Sources:")
            for s in result["sources"]:
                print(f"  - {s['source']} (score: {s['score']:.4f})")
    elif args.query:
        result = run_rag(args.query)
        print(f"Answer: {result['answer']}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()