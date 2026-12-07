# Free Discord Study Reminder

This sends a daily 6:00 PM India-time Discord ping using GitHub Actions and a Discord webhook. No paid hosting or OpenAI API is needed.

## Setup

1. In your private Discord server, create a channel for reminders.
2. Open **Edit Channel → Integrations → Webhooks → New Webhook**.
3. Copy the webhook URL. Keep it private.
4. Enable Developer Mode in Discord (User Settings → Advanced), right-click your profile, and copy your User ID.
5. Create a GitHub repository and upload these files, keeping the `.github/workflows/daily-reminder.yml` path.
6. In the GitHub repository, open **Settings → Secrets and variables → Actions → New repository secret**.
   - Name: `DISCORD_WEBHOOK_URL` — Value: your webhook URL.
   - Name: `DISCORD_USER_ID` — Value: your Discord user ID.
7. Open **Actions**, enable workflows if prompted, then select **Daily Discord Study Reminder → Run workflow** to test it.

The schedule is 6:00 PM IST daily. GitHub's scheduled runs can occasionally be delayed, so it may not arrive at the exact minute.

Never share your webhook URL or bot credentials publicly.
