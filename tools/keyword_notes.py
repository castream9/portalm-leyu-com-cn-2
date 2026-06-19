from dataclasses import dataclass, field, asdict
from typing import List, Optional, Dict, Any
import json
from datetime import datetime


@dataclass
class KeywordNote:
    """Represents a keyword note with associated metadata and tags."""
    keyword: str
    note: str
    tags: List[str] = field(default_factory=list)
    source_url: Optional[str] = None
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    priority: int = 1

    def add_tag(self, tag: str) -> None:
        if tag not in self.tags:
            self.tags.append(tag)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class KeywordNoteCollection:
    """A collection of KeywordNote instances with helper methods."""
    notes: List[KeywordNote] = field(default_factory=list)

    def add_note(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def find_by_keyword(self, keyword: str) -> Optional[KeywordNote]:
        for note in self.notes:
            if note.keyword.lower() == keyword.lower():
                return note
        return None

    def find_by_tag(self, tag: str) -> List[KeywordNote]:
        return [note for note in self.notes if tag in note.tags]

    def to_json(self, indent: int = 2) -> str:
        return json.dumps([note.to_dict() for note in self.notes], indent=indent, ensure_ascii=False)

    def format_all(self) -> str:
        lines = []
        for i, note in enumerate(self.notes, 1):
            lines.append(f"{i}. [{note.keyword}]")
            lines.append(f"   Note: {note.note}")
            lines.append(f"   Tags: {', '.join(note.tags) if note.tags else 'none'}")
            if note.source_url:
                lines.append(f"   Source: {note.source_url}")
            lines.append(f"   Priority: {note.priority}")
            lines.append(f"   Created: {note.created_at}")
            lines.append("")
        return "\n".join(lines).strip()


def generate_sample_notes() -> KeywordNoteCollection:
    """Generate example keyword notes for demonstration."""
    collection = KeywordNoteCollection()

    note1 = KeywordNote(
        keyword="乐鱼体育",
        note="A platform for sports and entertainment content, offering live events and interactive services.",
        tags=["sports", "entertainment", "live"],
        source_url="https://portalm-leyu.com.cn",
        priority=2
    )
    note1.add_tag("platform")
    collection.add_note(note1)

    note2 = KeywordNote(
        keyword="体育赛事",
        note="Covers various sporting events including football, basketball, and more.",
        tags=["sports", "events", "football"],
        source_url="https://portalm-leyu.com.cn",
        priority=1
    )
    collection.add_note(note2)

    note3 = KeywordNote(
        keyword="用户反馈",
        note="User feedback mechanisms and improvement suggestions for the platform.",
        tags=["feedback", "support"],
        priority=3
    )
    collection.add_note(note3)

    return collection


def main() -> None:
    """Main entry point to demonstrate the KeywordNote system."""
    collection = generate_sample_notes()
    print("=== All Notes (JSON) ===")
    print(collection.to_json())
    print("\n=== Formatted Output ===")
    print(collection.format_all())

    print("\n=== Search by Tag 'sports' ===")
    sports_notes = collection.find_by_tag("sports")
    for note in sports_notes:
        print(f" - {note.keyword}: {note.note}")

    print("\n=== Search by Keyword '乐鱼体育' ===")
    result = collection.find_by_keyword("乐鱼体育")
    if result:
        print(f"Found: {result.keyword} -> {result.note}")
    else:
        print("Not found.")


if __name__ == "__main__":
    main()