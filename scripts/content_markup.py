"""Text-node-only campaign emphasis; never modify URLs, attributes or metadata."""
from html import escape
from html.parser import HTMLParser
import re


class CampaignMarkup(HTMLParser):
    def __init__(self, name: str) -> None:
        super().__init__(convert_charrefs=False)
        if not name.strip():
            raise ValueError('Campaign name cannot be empty')
        self.pattern = re.compile(re.escape(name), re.IGNORECASE)
        self.parts: list[str] = []
        self.skipped: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.parts.append(self.get_starttag_text())
        if tag in {'script', 'style', 'textarea', 'strong'}:
            self.skipped.append(tag)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.parts.append(self.get_starttag_text())

    def handle_endtag(self, tag: str) -> None:
        self.parts.append(f'</{tag}>')
        if self.skipped and self.skipped[-1] == tag:
            self.skipped.pop()

    def handle_data(self, data: str) -> None:
        if self.skipped:
            self.parts.append(data)
        else:
            self.parts.append(self.pattern.sub(lambda match: f'<strong class="aid-highlight">{escape(match.group(0))}</strong>', data))

    def handle_entityref(self, name: str) -> None:
        self.parts.append(f'&{name};')

    def handle_charref(self, name: str) -> None:
        self.parts.append(f'&#{name};')

    def handle_comment(self, data: str) -> None:
        self.parts.append(f'<!--{data}-->')


def highlight_campaign(fragment: str, name: str) -> str:
    parser = CampaignMarkup(name)
    parser.feed(fragment)
    parser.close()
    return ''.join(parser.parts)
