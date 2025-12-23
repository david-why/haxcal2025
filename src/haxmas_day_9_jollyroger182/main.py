from textual.app import App, ComposeResult
from textual.widgets import Footer, Header, Button, Label, Markdown
from textual.containers import Grid, Vertical, Center
from textual.events import Mount
from textual.screen import Screen
from aiohttp.client import request
import datetime

class DayScreen(Screen):
    """Screen for a day of the advent calendar!"""
    
    CSS = """
    DayScreen {
        align: center middle;
    }
    
    #dialog {
        max-width: 100;
        height: auto;
        border: thick $primary;
        background: $surface;
        padding: 2;
        align: center middle;
    }
    
    #dialog Label {
        width: 100%;
        text-align: center;
        margin-bottom: 1;
    }
    
    #dialog Button {
        width: auto;
    }
    """
    
    BINDINGS = [('escape', 'close_modal', 'Close')]

    gifts = {
        1: "https://raw.githubusercontent.com/hackclub/hackmas-day-1/refs/heads/main/README.md",
        2: "https://raw.githubusercontent.com/hackclub/hackmas-day-2/refs/heads/main/README.md",
        3: "https://raw.githubusercontent.com/hackclub/hackmas-day-3/refs/heads/main/README.md",
        4: "https://raw.githubusercontent.com/hackclub/hackmas-day-4/refs/heads/main/README.md",
        5: "https://raw.githubusercontent.com/hackclub/hackmas-day-5/refs/heads/main/README.md",
        6: "https://raw.githubusercontent.com/hackclub/hackmas-day-6/refs/heads/main/README.md",
        7: "https://raw.githubusercontent.com/hackclub/hackmas-day-7/refs/heads/main/README.md",
        8: "https://raw.githubusercontent.com/hackclub/hackmas-day-8/refs/heads/main/README.md",
        9: "https://raw.githubusercontent.com/jeninh/hackmas-day-9/refs/heads/main/README.md",
        10: "https://raw.githubusercontent.com/hackclub/hackmas-day-10/refs/heads/main/README.md",
        11: "https://raw.githubusercontent.com/hackclub/hackmas-day-11/refs/heads/main/README.md",
        12: "https://raw.githubusercontent.com/hackclub/hackmas-day-12/refs/heads/main/README.md"
    }
    
    def __init__(self, day: int) -> None:
        self.day = day
        super().__init__()
        
        self.label = Markdown("Loading content, please wait...")
    
    def compose(self) -> ComposeResult:
        with Vertical(id="dialog"):
            yield self.label
            with Center():
                yield Button("Close", id="close")
    
    async def on_mount(self, event: Mount) -> None:
        async with request('GET', self.gifts[self.day]) as resp:
            text = await resp.text()
        self.label.update(text)
    
    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.dismiss()
        event.stop()
        
    def action_close_modal(self) -> None:
        self.dismiss()

class AdventCalendarApp(App):
    """A Textual app for an advent calendar."""
    
    CSS = """
    Grid {
        grid-size: 4 3;
        grid-gutter: 1 2;
    }
    
    Grid Button {
        width: 100%;
        height: 100%;
    }
    
    Grid Button:hover {
        background: $secondary;
    }
    
    Grid Button.opened {
        background: $success;
    }
    """
    
    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]
    START_DATE = datetime.date(2025, 12, 13)
    
    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        with Grid():
            for day in range(1, 13):
                yield Button(str(day), id=f"day-{day}")
        yield Footer()
    
    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button clicks."""
        button = event.button
        day = str(button.label)
        unlock_day = self.START_DATE + datetime.timedelta(days=int(day) - 1)
        if datetime.date.today() < unlock_day:
            self.notify(f"You will be able to unlock day {day} on {unlock_day}")
            return None
        if not button.has_class("opened"):
            button.add_class("opened")
        self.push_screen(DayScreen(int(day)))
    
    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

def main():
    app = AdventCalendarApp()
    app.run()

if __name__ == "__main__":
    main()