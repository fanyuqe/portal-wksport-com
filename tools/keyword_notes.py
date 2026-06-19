from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

# 示例数据中的关联信息
SAMPLE_URL = "https://portal-wksport.com"
SAMPLE_KEYWORD = "悟空体育"


@dataclass
class KeywordNote:
    """单个关键词笔记的数据结构"""
    keyword: str
    content: str
    source_url: str
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None
    priority: int = 0  # 0-默认，1-重要，2-紧急

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def formatted_brief(self) -> str:
        """返回简洁的单行摘要"""
        tag_part = f" [{', '.join(self.tags)}]" if self.tags else ""
        return f"[{self.priority}] {self.keyword}{tag_part} ({self.source_url})"

    def formatted_detail(self) -> str:
        """返回详细的多行文本"""
        lines = [
            f"关键词：{self.keyword}",
            f"来源：{self.source_url}",
            f"创建时间：{self.created_at}",
            f"优先级：{self.priority}",
            f"标签：{', '.join(self.tags) if self.tags else '无'}",
            f"内容：{self.content}",
        ]
        return "\n".join(lines)


@dataclass
class KeywordNoteCollection:
    """一组关键词笔记的集合"""
    title: str
    notes: List[KeywordNote] = field(default_factory=list)

    def add_note(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def filter_by_keyword(self, keyword: str) -> List[KeywordNote]:
        return [n for n in self.notes if keyword.lower() in n.keyword.lower()]

    def filter_by_tag(self, tag: str) -> List[KeywordNote]:
        return [n for n in self.notes if tag in n.tags]

    def filter_by_priority(self, priority: int) -> List[KeywordNote]:
        return [n for n in self.notes if n.priority == priority]

    def format_all_briefs(self) -> str:
        """返回所有笔记的摘要列表"""
        parts = [f"# {self.title}"]
        for i, note in enumerate(self.notes, 1):
            parts.append(f"{i}. {note.formatted_brief()}")
        return "\n".join(parts)

    def format_all_details(self) -> str:
        """返回所有笔记的详细内容"""
        parts = [f"# {self.title}"]
        for i, note in enumerate(self.notes, 1):
            parts.append(f"--- 笔记 {i} ---")
            parts.append(note.formatted_detail())
            parts.append("")
        return "\n".join(parts)


def build_sample_collection() -> KeywordNoteCollection:
    """构建一组示例关键词笔记"""
    collection = KeywordNoteCollection(title="热门赛事关键词笔记")

    note1 = KeywordNote(
        keyword=SAMPLE_KEYWORD,
        content="一个综合体育赛事平台，提供多种体育项目的直播和资讯服务。",
        source_url=SAMPLE_URL,
        tags=["体育", "赛事", "直播"],
        priority=1,
    )

    note2 = KeywordNote(
        keyword="NBA",
        content="美国职业篮球联赛，全球最具影响力的篮球赛事之一。",
        source_url="https://www.nba.com",
        tags=["篮球", "美国", "职业联赛"],
        priority=2,
    )

    note3 = KeywordNote(
        keyword="世界杯",
        content="国际足联世界杯，每四年举办一次的世界级足球赛事。",
        source_url="https://www.fifa.com",
        tags=["足球", "国际赛事", "世界杯"],
        priority=1,
    )

    note4 = KeywordNote(
        keyword="电竞",
        content="电子竞技，近年来发展迅速的竞技体育新形式。",
        source_url=SAMPLE_URL,
        tags=["电竞", "游戏", "竞技"],
        priority=0,
    )

    for note in [note1, note2, note3, note4]:
        collection.add_note(note)

    return collection


def main():
    collection = build_sample_collection()
    print("=== 所有笔记摘要 ===")
    print(collection.format_all_briefs())
    print("\n=== 按关键词筛选（悟空体育） ===")
    for note in collection.filter_by_keyword("悟空"):
        print(note.formatted_detail())
    print("\n=== 按优先级筛选（紧急-2） ===")
    for note in collection.filter_by_priority(2):
        print(note.formatted_brief())


if __name__ == "__main__":
    main()