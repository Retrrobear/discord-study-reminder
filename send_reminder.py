
import os
import json
import asyncio
import subprocess
from datetime import date
from zoneinfo import ZoneInfo

import discord

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL_ID = int(os.environ["CHANNEL_ID"])
USER_ID = int(os.environ["DISCORD_USER_ID"])

START_DATE = date(2026, 12, 8)
DATA_FILE = "progress.json"

# Three-month phases, with a different focus each month.
MONTHLY_FOCUS = [
    ["Excel fundamentals", "Excel formulas and data cleaning", "SQL fundamentals"],
    ["Power BI fundamentals", "Power BI dashboards and DAX", "Business analysis and process mapping"],
    ["ERP fundamentals", "SAP procurement and inventory", "SAP sales and ERP case study"],
    ["Portfolio projects", "Project documentation", "Internship preparation and German A1"],
    ["CV and LinkedIn", "Interview preparation", "German A2 and job readiness"],
    ["Job applications", "Interview practice and applications", "International job search"],
]

DAILY_TOPICS = [
    [
        "Review notes and practise previous topics",
        "Learn the basics and navigation",
        "Study formulas and functions",
        "Practise conditional formulas",
        "Work with sorting, filtering and data cleaning",
        "Learn SQL SELECT, FROM and WHERE",
        "Practise SQL conditions, ORDER BY and LIMIT",
    ],
    [
        "Review and improve your previous work",
        "Learn how to import data",
        "Practise data transformation",
        "Study charts and visualisations",
        "Learn measures and basic DAX",
        "Build a small dashboard",
        "Review and document your work",
    ],
    [
        "Review ERP concepts",
        "Study business workflows",
        "Learn procurement processes",
        "Study inventory management",
        "Study sales workflows",
        "Map a business process",
        "Document an ERP case study",
    ],
    [
        "Review your portfolio",
        "Improve your Excel project",
        "Improve your SQL project",
        "Improve your Power BI project",
        "Write requirements and user stories",
        "Research internship opportunities",
        "Review your progress",
    ],
    [
        "Review your CV",
        "Improve your LinkedIn profile",
        "Practise explaining your projects",
        "Study common interview questions",
        "Practise business analysis scenarios",
        "Research suitable job roles",
        "Review German and professional communication",
    ],
    [
        "Review job listings",
        "Find junior business analyst roles",
        "Find ERP trainee roles",
        "Tailor your CV to a job",
        "Practise interview questions",
        "Research international opportunities",
        "Review applications and plan next steps",
    ],
]


def load_progress():
    if not os.path.exists(DATA_FILE):
        return {"backlog": [], "history": []}

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_progress(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    # Save progress in the GitHub repository.
    subprocess.run(["git", "config", "user.name", "Study Reminder Bot"],
                   check=False)
    subprocess.run(["git", "config", "user.email", "study-bot@users.noreply.github.com"],
                   check=False)
    subprocess.run(["git", "add", DATA_FILE], check=False)

    result = subprocess.run(["git", "diff", "--cached", "--quiet"],
                            check=False)

    if result.returncode != 0:
        subprocess.run(
            ["git", "commit", "-m", "Update study progress"],
            check=False
        )
        subprocess.run(["git", "push"], check=False)


def generate_tasks():
    today = date.today()
    today = date.fromisoformat(
        date.today().isoformat()
    )

    # Calculate the roadmap phase using the Indian calendar date.
    from datetime import datetime
    today = datetime.now(ZoneInfo("Asia/Kolkata")).date()

    days = max(0, (today - START_DATE).days)
    month = min(days // 30, 17)
    phase = month // 3
    month_in_phase = month % 3
    week = (days % 30) // 7 + 1
    weekday = today.weekday()

    focus = MONTHLY_FOCUS[phase][month_in_phase]
    topic = DAILY_TOPICS[phase][weekday]

    german_level = "A1" if month < 12 else "A2"

    return [
        f"Study (45 min): {focus} — {topic}. Week {week}.",
        f"Practise (45 min): Complete an exercise or add something practical to your portfolio related to {topic}.",
        f"German (30 min): Complete a {german_level} lesson and revise vocabulary.",
    ]


class TaskView(discord.ui.View):
    def __init__(self, task, task_number, statuses):
        super().__init__(timeout=None)
        self.task = task
        self.task_number = task_number
        self.statuses = statuses
        self.current_status = None

    async def choose(self, interaction, status):
        if interaction.user.id != USER_ID:
            await interaction.response.send_message(
                "These study buttons are only for the assigned user.",
                ephemeral=True
            )
            return

        self.current_status = status
        self.statuses[self.task_number] = status

        styles = {
            "Done": discord.ButtonStyle.success,
            "Doing": discord.ButtonStyle.primary,
            "Postpone": discord.ButtonStyle.secondary,
        }

        for button in self.children:
            original = button.label.replace(" ✓", "")
            button.label = original + (" ✓" if original == status else "")
            button.style = (
                styles[status] if original == status
                else discord.ButtonStyle.secondary
            )

        await interaction.response.edit_message(
            content=f"**{self.task}**\nStatus: **{status}**",
            view=self
        )

    @discord.ui.button(label="Done", style=discord.ButtonStyle.secondary)
    async def done(self, interaction, button):
        await self.choose(interaction, "Done")

    @discord.ui.button(label="Doing", style=discord.ButtonStyle.secondary)
    async def doing(self, interaction, button):
        await self.choose(interaction, "Doing")

    @discord.ui.button(label="Postpone", style=discord.ButtonStyle.secondary)
    async def postpone(self, interaction, button):
        await self.choose(interaction, "Postpone")


class StudyBot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.none())
        self.started = False

    async def on_ready(self):
        if self.started:
            return

        self.started = True
        asyncio.create_task(self.run_study_day())

    async def run_study_day(self):
        channel = await self.fetch_channel(CHANNEL_ID)
        progress = load_progress()

        old_tasks = progress.get("backlog", [])
        new_tasks = generate_tasks()

        combined = old_tasks + new_tasks
        tasks = combined[:5]
        overflow = combined[5:]

        statuses = {}

        await channel.send(
            f"<@{USER_ID}> **Your study plan for today**\n\n"
            + "\n".join(
                f"**{i + 1}.** {task}"
                for i, task in enumerate(tasks)
            )
            + "\n\nYour progress check-in will arrive in one hour."
        )

        # Wait one hour after the 6 PM reminder.
        await asyncio.sleep(3600)

        await channel.send(
            f"<@{USER_ID}> **Study progress check-in**\n"
            "Choose one status for each task below. "
            "You have one hour to update them."
        )

        messages = []

        for i, task in enumerate(tasks):
            view = TaskView(task, i, statuses)
            message = await channel.send(
                f"**{task}**\nStatus: Not selected",
                view=view
            )
            messages.append((message, view))

        # Keep buttons available for one hour.
        await asyncio.sleep(3600)

        remaining = list(overflow)

        for i, (message, view) in enumerate(messages):
            status = statuses.get(i, "Not selected")

            if status != "Done":
                remaining.append(tasks[i])

            for button in view.children:
                button.disabled = True

            try:
                await message.edit(view=view)
            except discord.HTTPException:
                pass

        progress["backlog"] = remaining
        progress.setdefault("history", []).append({
            "date": date.today().isoformat(),
            "completed": sum(
                1 for status in statuses.values() if status == "Done"
            ),
            "carried_forward": len(remaining)
        })

        progress["history"] = progress["history"][-60:]
        save_progress(progress)

        await channel.send(
            f"<@{USER_ID}> **Today's check-in is closed.**\n"
            f"Completed: {sum(1 for s in statuses.values() if s == 'Done')}\n"
            f"Carried forward: {len(remaining)} task(s).\n"
            "Your progress has been saved."
        )

        await self.close()


async def main():
    bot = StudyBot()
    await bot.start(BOT_TOKEN)


if __name__ == "__main__":
    asyncio.run(main())
