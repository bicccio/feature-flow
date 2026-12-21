#!/usr/bin/env python3
"""Summarize Codex rollout usage for one conversation without changing its logs."""

import argparse
import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from uuid import UUID


# Standard Codex credits per million tokens, checked 2026-12-03.
# https://learn.chatgpt.com/docs/pricing#token-rates
RATES = {
    "gpt-6.2-astra": (200, 10, 1000),
    "gpt-6-astra": (250, 25, 1250),
    "gpt-6.2-sol": (50, 2.5, 250),
    "gpt-6.1-sol": (50, 2.5, 250),
    "gpt-6-sol": (50, 5, 250),
    "gpt-6-luna": (2.5, 0.25, 12.5),
    "gpt-6.1-terra": (25, 1.25, 125),
}


@dataclass
class Turn:
    root_id: str
    model: str | None = None
    usage: dict | None = None
    status: str | None = None
    ended_at: str | None = None
    duration_ms: int | None = None
    agents: set[str] = field(default_factory=set)
    notes: list[str] = field(default_factory=list)


def read_turns(codex_dir, thread_id, root_ids=None):
    thread_id = str(UUID(thread_id))
    for folder in ("sessions", "archived_sessions"):
        path = next((codex_dir / folder).rglob(f"rollout-*-{thread_id}.jsonl"), None)
        if path is not None:
            break
    else:
        return {}

    turns = {}
    with path.open(encoding="utf-8") as rollout:
        for line in rollout:
            if not line.endswith("\n"):
                break  # The client may still be writing the last event.
            event = json.loads(line)
            kind = event["type"]
            if kind not in {"event_msg", "turn_context", "token_usage_record"}:
                continue
            payload = event["payload"]
            turn_id = payload.get("turn_id")
            previous = turns.get(turn_id)
            root_id = payload.get("root_turn_id") or (previous.root_id if previous else turn_id)
            if not turn_id or (root_ids is not None and root_id not in root_ids):
                continue
            turn = previous or Turn(root_id)
            turns[turn_id] = turn
            turn.root_id = root_id
            if kind == "turn_context":
                turn.model = payload.get("model")
            elif kind == "token_usage_record" and payload.get("thread_id") == thread_id:
                # Each record already includes all previous calls in this turn.
                turn.usage = payload.get("turn_token_usage")
            elif payload.get("type") == "item_completed":
                item = payload.get("item", {})
                if item.get("type") == "SubAgentActivity" and item.get("kind") in {"started", "interacted"}:
                    turn.agents.add(item["agent_thread_id"])
            elif payload.get("type") in {"task_complete", "turn_aborted"}:
                turn.status = "completed" if payload["type"] == "task_complete" else "interrupted"
                turn.ended_at = event.get("timestamp")
                turn.duration_ms = payload.get("duration_ms")
                message = payload.get("last_agent_message") or ""
                turn.notes = [
                    line.split(" ", 1)[1] for line in message.splitlines()
                    if line.startswith(("**Delegation** ", "**Delega** "))
                ]
    return turns


def counters(turn):
    if not turn.status or not turn.usage:
        return None
    total_input = turn.usage.get("input_tokens")
    cached_input = turn.usage.get("cached_input_tokens")
    output = turn.usage.get("output_tokens")
    if not all(type(count) is int and count >= 0 for count in (total_input, cached_input, output)):
        return None
    if cached_input > total_input:
        return None
    uncached_input = total_input - cached_input
    rates = RATES.get(turn.model)
    return {
        "input_uncached": uncached_input,
        "input_cached": cached_input,
        "output": output,
        "tokens": total_input + output,
        "credits_standard": (
            (uncached_input * rates[0] + cached_input * rates[1] + output * rates[2]) / 1_000_000
            if rates else None
        ),
    }


def summarize(turn_id, turn, agent_turns):
    agents = []
    missing = 0
    for agent_id in sorted(turn.agents):
        matching = [
            {"model": child.model, "status": child.status, "usage": counters(child)}
            for child in agent_turns[agent_id].values() if child.root_id == turn_id
        ]
        if not matching or any(child["usage"] is None for child in matching):
            missing += 1
        agents.extend(matching)

    main_usage = counters(turn)
    complete = main_usage is not None and not missing and (bool(agents) or not turn.notes)
    totals = None
    if complete:
        usage = [main_usage, *(agent["usage"] for agent in agents)]
        tokens = sum(count["tokens"] for count in usage)
        credits = [count["credits_standard"] for count in usage]
        totals = {
            "tokens": tokens,
            "delegated_token_pct": round(100 * (tokens - main_usage["tokens"]) / tokens, 1) if tokens else None,
            "credits_standard": round(sum(credits), 6) if None not in credits else None,
        }
    return {
        "turn_id": turn_id,
        "ended_at": turn.ended_at,
        "status": turn.status,
        "duration_ms": turn.duration_ms,
        "main": {"model": turn.model, "usage": main_usage},
        "agents": agents,
        "agent_count": len(turn.agents),
        "missing_agent_logs_or_usage": missing,
        "totals": totals,
        "notes": turn.notes,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("thread_id", nargs="?", default=os.environ.get("CODEX_THREAD_ID"))
    parser.add_argument("--turn", help="Include this turn even if it had no subagents")
    args = parser.parse_args()
    if not args.thread_id:
        parser.error("Pass a conversation ID or run inside a local Codex conversation")
    codex_dir = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")

    try:
        turns = read_turns(codex_dir, args.thread_id)
        selected = {
            turn_id: turn for turn_id, turn in turns.items()
            if turn.status and turn.root_id == turn_id
            and (turn_id == args.turn if args.turn else turn.agents or turn.notes)
        }
        agent_ids = {agent_id for turn in selected.values() for agent_id in turn.agents}
        agent_turns = {
            agent_id: read_turns(codex_dir, agent_id, selected) for agent_id in agent_ids
        }
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Codex rollout unavailable or unsupported ({type(error).__name__})\n")

    print(json.dumps({
        "rollout_found": bool(turns),
        "turns": [summarize(turn_id, turn, agent_turns) for turn_id, turn in selected.items()],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
