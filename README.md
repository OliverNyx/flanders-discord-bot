### A bot for sharing your favourite references!

A discord bot with commands surrounding The Simpsons, Futurama, Rick and Morty and more!

Flanders provides commands for sharing gifs and comics from The Simpsons, Futurama and Rick and Morty.

Flanders uses [Frinkiac](https://frinkiac.com/), [Morbotron](https://morbotron.com/) and [Master of All Science](https://masterofallscience.com/) to share the requested Simpsons, Futurama and Rick and Morty images/gifs with their subtitles.

## Add Flanders to your Discord Server

For example:

`/simpsons nothing at all`

`/futurama shut up and take my money`

`/rickandmorty you pass butter`

Then press the **Send Gif** or **Send Comic** button to share the reference in the channel!

> [!TIP]
> You can also edit the captions used in the gif/comic before sending by using the **Edit Captions** button!

## Architecture

Flanders is built around a service-oriented architecture with three core layers.

### TV Show Search & Caching

The TV cog (`flanders/cogs/tv.py`) maintains a per-user episode cache to ensure personalised search results. Each user's episode data is cached independently inside `api_cache`, keyed by `user_id`. When a user runs `/simpsons` or `/futurama`, the bot checks the user's personal cache before hitting the Frinkiac or Morbotron APIs.

User subtitle and search preferences are stored in `user_preferences` and loaded fresh on each command — there is no in-memory preference cache.

### Trivia System & Leaderboard

The trivia system manages live match state through `TriviaMatch` (in-memory) and persists all results through the `TriviaDB` service class.

**Leaderboard updates are handled entirely by the Python layer:**

- As each answer is submitted, `TriviaDB.insert_answer()` records the raw result
- After each round ends, `TriviaDB.complete_round()` computes round statistics and writes the updated scores, streaks, and fastest answer times directly to the `leaderboard` table
- After the match ends, `TriviaDB.complete_match()` aggregates all round results and updates final leaderboard stats including wins, losses, total score, and longest streak
- The `LeaderboardManager` utility (`flanders/utils/stats_manager.py`) handles vote multiplier calculations applied to all point gains

### User Preferences

User preferences (font, size, color, season filters) are stored per-show as JSONB in `user_preferences`. The `PreferencesDB` class manages all reads and upserts. Changes are applied immediately with no caching layer.

## Running

I'd prefer that instead of running an instance of Flanders yourself you'd just [Invite Flanders](https://discordapp.com/oauth2/authorize?client_id=221609683562135553&scope=bot&permissions=19456) to your own server.

[Or go ahead anyway.](https://raw.githubusercontent.com/MitchellAW/MitchellAW.github.io/refs/heads/master/images/im-a-sign-not-a-cop.jpg)

```sh
cp example.env .env
```

Build and run with docker compose:

```sh
docker compose build
docker compose up -d
```
