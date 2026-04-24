"""Entry point for the AI multi-agent app builder."""

from __future__ import annotations

from orchestrator import run_pipeline


def main() -> None:
    print("🚀 AI Full-Stack App Builder (Multi-Agent System)\n")

    try:
        user_input = input("💡 Enter your app idea:\n> ").strip()
        if not user_input:
            raise ValueError("Input cannot be empty.")

        result = run_pipeline(user_input)

        print(f"\n{result}")
        print("\n✅ Project generated at ./generated_app")

    except KeyboardInterrupt:
        print("\n\n❌ Cancelled by user.")
    except Exception as exc:
        print(f"\n❌ Error: {exc}")


if __name__ == "__main__":
    main()
