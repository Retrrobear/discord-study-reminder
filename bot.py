
import os
import json
import asyncio
import subprocess
from datetime import date, datetime
from zoneinfo import ZoneInfo

import discord

# ================= CONFIGURATION =================

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL_ID = int(os.environ["CHANNEL_ID"])
USER_ID = int(os.environ["DISCORD_USER_ID"])

INDIA = ZoneInfo("Asia/Kolkata")
START_DATE = date(2026, 12, 8)
DATA_FILE = "progress.json"

# ================= 18-MONTH ROADMAP =================

ROADMAP = [
    {
        "focus": "Excel fundamentals",
        "tasks": [
            "Learn Excel interface, rows, columns and cells",
            "Practise data entry and formatting",
            "Learn SUM, AVERAGE and COUNT",
            "Practise IF, SUMIF and COUNTIF",
            "Learn sorting, filtering and tables",
            "Create a retail sales spreadsheet",
            "Revise Excel topics"
        ]
    },
    {
        "focus": "SQL fundamentals",
        "tasks": [
            "Learn databases and tables",
            "Practise SELECT and FROM",
            "Practise WHERE conditions",
            "Learn ORDER BY and LIMIT",
            "Learn COUNT, SUM and AVG",
            "Practise SQLBolt exercises",
            "Revise SQL queries"
        ]
    },
    {
        "focus": "Excel and SQL projects",
        "tasks": [
            "Clean a retail sales dataset",
            "Use Excel formulas on the dataset",
            "Write SQL queries for sales data",
            "Practise GROUP BY and HAVING",
            "Combine Excel and SQL analysis",
            "Build a small sales analysis project",
            "Document your project"
        ]
    },
    {
        "focus": "Power BI fundamentals",
        "tasks": [
            "Learn Power BI interface",
            "Import Excel data",
            "Learn Power Query",
            "Clean and transform data",
            "Create charts and tables",
            "Learn filters and slicers",
            "Revise Power BI basics"
        ]
    },
    {
        "focus": "Power BI dashboards",
        "tasks": [
            "Learn data modelling",
            "Understand relationships",
            "Learn basic DAX",
            "Create calculated measures",
            "Build a sales dashboard",
            "Improve dashboard layout",
            "Document your dashboard"
        ]
    },
    {
        "focus": "Business analysis",
        "tasks": [
            "Understand the role of a business analyst",
            "Learn stakeholder requirements",
            "Practise requirement gathering",
            "Write user stories",
            "Learn acceptance criteria",
            "Study use case diagrams",
            "Document a sample business requirement"
        ]
    },
    {
        "focus": "Business process mapping",
        "tasks": [
            "Learn business process concepts",
            "Study BPMN basics",
            "Create a simple process flowchart",
            "Map an order management process",
            "Understand process improvement",
            "Practise documenting workflows",
            "Review your process diagrams"
        ]
    },
    {
        "focus": "ERP fundamentals",
        "tasks": [
            "Understand what ERP systems do",
            "Study ERP business modules",
            "Learn procurement workflows",
            "Learn inventory workflows",
            "Learn sales workflows",
            "Study how departments share data",
            "Document an ERP workflow"
        ]
    },
    {
        "focus": "SAP fundamentals",
        "tasks": [
            "Explore SAP Learning resources",
            "Understand SAP navigation and concepts",
            "Study procurement processes",
            "Study inventory management",
            "Study sales processes",
            "Explore SAP business scenarios",
            "Document an SAP case study"
        ]
    },
    {
        "focus": "Portfolio development",
        "tasks": [
            "Review your Excel project",
            "Improve your SQL project",
            "Improve your Power BI dashboard",
            "Create a business requirements document",
            "Create a process flow diagram",
            "Build an ERP case study",
            "Organise your portfolio"
        ]
    },
    {
        "focus": "Internship preparation",
        "tasks": [
            "Research business analyst internships",
            "Research ERP trainee internships",
            "Practise Excel interview questions",
            "Practise SQL interview questions",
            "Practise explaining your projects",
            "Improve professional communication",
            "Review internship applications"
        ]
    },
    {
        "focus": "German A1",
        "tasks": [
            "Learn German greetings and introductions",
            "Practise German pronunciation",
            "Learn numbers and dates",
            "Learn common verbs",
            "Practise basic sentence structure",
            "Learn everyday vocabulary",
            "Revise German A1"
        ]
    },
    {
        "focus": "German A1 and career preparation",
        "tasks": [
            "Practise German listening",
            "Practise German reading",
            "Revise German grammar",
            "Practise introducing yourself",
            "Review business analyst job descriptions",
            "Practise explaining your portfolio",
            "Review your career progress"
        ]
    },
    {
        "focus": "CV and LinkedIn",
        "tasks": [
            "Create a professional CV",
            "Improve your LinkedIn profile",
            "Add your projects to your portfolio",
            "Write project descriptions",
            "Research suitable job titles",
            "Practise interview introductions",
            "Review your CV"
        ]
    },
    {
        "focus": "Interview preparation",
        "tasks": [
            "Practise Excel interview questions",
            "Practise SQL interview questions",
            "Practise Power BI questions",
            "Practise business analysis scenarios",
            "Practise explaining ERP workflows",
            "Complete a mock interview",
            "Review weak areas"
        ]
    },
    {
        "focus": "German A2",
        "tasks": [
            "Study German A2 vocabulary",
            "Practise German sentence structure",
            "Study common German verbs",
            "Practise listening exercises",
            "Practise reading exercises",
            "Write short German paragraphs",
            "Revise German A2"
        ]
    },
    {
        "focus": "Job applications",
        "tasks": [
            "Find junior business analyst roles",
            "Find ERP trainee roles",
            "Research international employers",
            "Tailor your CV to a vacancy",
            "Practise job interviews",
            "Research work visa requirements",
            "Review applications"
        ]
    },
    {
        "focus": "Final career preparation",
        "tasks": [
            "Review your complete portfolio",
            "Improve your weakest technical skill",
            "Practise business analysis scenarios",
            "Practise ERP workflow explanations",
            "Research international opportunities",
            "Prepare for interviews",
            "Review your 18-month progress"
        ]
    }
]

# ================= PROGRESS STORAGE =================

def load_progress():
    if not os.path.exists(DATA_FILE):
        return {"backlog": [], "history": []}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {"backlog": [], "history": []}


def save_progress(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    subprocess.run(
        ["git", "config", "user.name", "Study Reminder Bot"],
        check=False
    )
    subprocess.run(
        ["git", "config", "user.email",
         "study-bot@users.noreply.github.com"],
        check=False
    )
    subprocess.run(["git", "add", DATA_FILE], check=False)

    result = subprocess.run(
        ["git", "diff", "--cached", "--quiet"],
        check=False
    )

    if result.returncode != 0:
        subprocess.run(
            ["git", "commit", "-m", "Update study progress"],
            check=False
        )
        subprocess.run(["git", "push"], check=False)


# ================= TASK GENERATION =================

def generate_tasks():
    today = datetime.now(INDIA).date()
    days = max(0, (today - START_DATE).days)

    # 18 months represented as 18 monthly stages.
    month = min(days // 30, 17)
    roadmap = ROADMAP[month]

    weekday = today.weekday()
    daily_task = roadmap["tasks"][weekday]

    german_level = "A1" if month < 12 else "A2"

    return [
        f"Main study (45 min): {roadmap['focus']} — {daily_task}.",
        f"Practical work (45 min): Complete an exercise or add something to your portfolio related to {roadmap['focus']}.",
        f"German (30 min): Complete a {german_level} lesson and revise vocabulary."
    ]


# ================= DISCORD BUTTONS =================

class TaskView(discord.ui.View):

    def __init__(self, task, task_number, statuses):
        super().__init__(timeout=None)
        self.task = task
        self.task_number = task_number
        self.statuses = statuses

    async def choose(self, interaction, status):

        if interaction.user.id != USER_ID:
            await interaction.response.send_message(
                "These buttons are only for the assigned user.",
                ephemeral=True
            )
            return

        self.statuses[self.task_number] = status

        styles = {
            "Done": discord.ButtonStyle.success,
            "Doing": discord.ButtonStyle.primary,
            "Postpone": discord.ButtonStyle.secondary
        }

        for button in self.children:
            button.style = (
                styles[status]
                if button.label == status
                else discord.ButtonStyle.secondary
            )

        await interaction.response.edit_message(
            content=f"**{self.task}**\nSelected status: **{status}**",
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


# ================= MAIN BOT =================

class StudyBot(discord.Client):

    def __init__(self):
        super().__init__(intents=discord.Intents.none())
        self.started = False

    async def on_ready(self):

        if self.started:
            return

        self.started = True
        print(f"Logged in as {self.user}")

        asyncio.create_task(self.run_study_day())

    async def run_study_day(self):

        channel = await self.fetch_channel(CHANNEL_ID)
        progress = load_progress()

        today = datetime.now(INDIA).date().isoformat()

        # Prevent accidental duplicate daily runs.
        if progress.get("last_run") == today:
            await channel.send(
                "Today's study reminder has already been sent."
            )
            await self.close()
            return

        old_tasks = progress.get("backlog", [])
        new_tasks = generate_tasks()

        combined = old_tasks + new_tasks

        # Limit the daily workload to five tasks.
        tasks = combined[:5]
        overflow = combined[5:]

        statuses = {}

        # 6 PM reminder.
        await channel.send(
            f"<@{USER_ID}> **YOUR DAILY STUDY PLAN**\n\n"
            + "\n".join(
                f"**{i + 1}.** {task}"
                for i, task in enumerate(tasks)
            )
            + "\n\nYour progress check-in will arrive in one hour."
        )

        # Wait until 7 PM.
        await asyncio.sleep(3600)

        await channel.send(
            f"<@{USER_ID}> **YOUR PROGRESS CHECK-IN**\n\n"
            "Choose Done, Doing or Postpone for each task.\n"
            "You have one hour to respond."
        )

        messages = []

        for i, task in enumerate(tasks):
            view = TaskView(task, i, statuses)

            message = await channel.send(
                f"**{task}**\nSelected status: Not selected",
                view=view
            )

            messages.append((message, view))

        # Wait until 8 PM.
        await asyncio.sleep(3600)

        remaining = list(overflow)

        completed = 0
        doing = 0
        postponed = 0

        for i, (message, view) in enumerate(messages):

            status = statuses.get(i, "Not selected")

            if status == "Done":
                completed += 1
            else:
                remaining.append(tasks[i])

                if status == "Doing":
                    doing += 1
                elif status == "Postpone":
                    postponed += 1

            for button in view.children:
                button.disabled = True

            try:
                await message.edit(view=view)
            except discord.HTTPException:
                pass

        progress["backlog"] = remaining
        progress["last_run"] = today

        progress.setdefault("history", []).append({
            "date": today,
            "completed": completed,
            "doing": doing,
            "postponed": postponed,
            "carried_forward": len(remaining)
        })

        progress["history"] = progress["history"][-60:]

        save_progress(progress)

        await channel.send(
            f"<@{USER_ID}> **TODAY'S CHECK-IN CLOSED**\n\n"
            f"Completed: {completed}\n"
            f"Doing: {doing}\n"
            f"Postponed: {postponed}\n"
            f"Carried forward: {len(remaining)}\n\n"
            "Your progress has been saved."
        )

        await self.close()


# ================= START =================

async def main():
    bot = StudyBot()
    await bot.start(BOT_TOKEN)


if __name__ == "__main__":
    asyncio.run(main())
