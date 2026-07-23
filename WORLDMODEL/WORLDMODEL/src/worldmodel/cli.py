from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from .contribution import build_proposal
from .engine import WorldModelEngine
from .report import build_report


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(
        prog="worldmodel",
        description="Boot, interact with, remember, replay, and publish mapping surfaces.",
    )
    root.add_argument("--home", type=Path, default=Path(".worldmodel"))
    commands = root.add_subparsers(dest="command", required=True)

    boot = commands.add_parser("boot")
    boot.add_argument("target")
    boot.add_argument("--profile")
    boot.add_argument(
        "--mode",
        choices=["behavioral", "architectural", "hybrid", "speculative"],
        default="hybrid",
    )
    boot.add_argument(
        "--entropy",
        choices=["conservative", "balanced", "exploratory"],
        default="balanced",
    )
    boot.add_argument("--seed", type=int, default=0)

    interact = commands.add_parser("interact")
    interact.add_argument("verb", choices=["click", "launch", "open-file", "set"])
    interact.add_argument("value")

    commands.add_parser("inspect")

    state = commands.add_parser("state")
    state.add_argument("action", choices=["save", "load"])
    state.add_argument("name")

    branch = commands.add_parser("branch")
    branch.add_argument("action", choices=["create", "switch", "list"])
    branch.add_argument("name", nargs="?")

    verify = commands.add_parser("verify")
    verify.add_argument("subject", choices=["replay"])

    report = commands.add_parser("report")
    report.add_argument("action", choices=["build"])

    contribute = commands.add_parser("contribute")
    contribute.add_argument("action", choices=["propose"])
    contribute.add_argument("--base-ref", default="branch-main")
    contribute.add_argument("--summary", required=True)
    contribute.add_argument("--evidence", action="append", default=[])
    contribute.add_argument("--failing-before", action="append", default=[])
    contribute.add_argument("--passing-after", action="append", default=[])
    contribute.add_argument("--uncertainty", action="append", default=[])

    commands.add_parser("profiles")
    return root


def _summary(state: object) -> str:
    payload = state.as_dict()  # type: ignore[attr-defined]
    return json.dumps(
        {
            "map_id": payload["map_id"],
            "target": payload["target"],
            "profile": payload["profile"],
            "mode": payload["mode"],
            "logical_time": payload["logical_time"],
            "branch": payload["branch"],
            "state_hash": payload["state_hash"],
            "entropy_bits": payload["entropy_bits"],
            "coherence": payload["coherence"],
            "active_app": payload["active_app"],
            "ui": payload["ui"],
        },
        sort_keys=True,
        indent=2,
    )


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    engine = WorldModelEngine(args.home)
    try:
        if args.command == "boot":
            state = engine.boot(
                args.target,
                profile=args.profile,
                mode=args.mode,
                entropy_policy=args.entropy,
                seed=args.seed,
            )
            print("BOOT SUCCESS")
            print(_summary(state))
        elif args.command == "interact":
            print(_summary(engine.interact(args.verb, args.value)))
        elif args.command == "inspect":
            print(_summary(engine.current()))
        elif args.command == "state":
            if args.action == "save":
                print(engine.save(args.name))
            else:
                print(_summary(engine.load(args.name)))
        elif args.command == "branch":
            if args.action == "list":
                print("\n".join(engine.store.branch_names()))
            elif not args.name:
                raise ValueError("branch name is required")
            elif args.action == "create":
                print(_summary(engine.create_branch(args.name)))
            else:
                print(_summary(engine.switch_branch(args.name)))
        elif args.command == "verify":
            result = engine.verify_replay()
            print(json.dumps(result, sort_keys=True, indent=2))
            return 0 if result["verified"] else 2
        elif args.command == "report":
            print(build_report(engine))
        elif args.command == "contribute":
            print(
                build_proposal(
                    engine,
                    base_ref=args.base_ref,
                    summary=args.summary,
                    evidence=args.evidence,
                    failing_before=args.failing_before,
                    passing_after=args.passing_after,
                    remaining_uncertainty=args.uncertainty,
                )
            )
        elif args.command == "profiles":
            print("\n".join(engine.registry.names()))
        return 0
    except (FileNotFoundError, KeyError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
