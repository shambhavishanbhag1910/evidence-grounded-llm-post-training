"""Transform validated records into chat-style SFT examples."""

from typing import Any


def build_sft_example(record: dict[str, Any]) -> dict[str, Any]:
    evidence = "\n".join(f"[{item['source_id']}] {item['text']}" for item in record["evidence"])
    return {
        "id": record["id"],
        "messages": [
            {
                "role": "system",
                "content": "Answer only from supplied evidence and cite source IDs.",
            },
            {"role": "user", "content": f"Evidence:\n{evidence}\n\nQuestion: {record['question']}"},
            {"role": "assistant", "content": record["answer"]},
        ],
    }
