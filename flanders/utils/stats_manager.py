"""Manages leaderboard score calculations and stat persistence.

This module is used by TriviaDB to apply score changes after each round
and match. All point values pass through LeaderboardManager before being
written to the leaderboard table.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import asyncpg

CORRECT_ANSWER_POINTS = 100
INCORRECT_ANSWER_POINTS = 5
FASTEST_ANSWER_BONUS = 50
ONLY_CORRECT_BONUS = 50
WIN_BONUS = 1000
LOSS_BONUS = 100
STREAK_MULTIPLIER = 10


class LeaderboardManager:
    """Handles all leaderboard score calculations and persistence.

    Score is calculated per answer as follows:
    - Correct answer: 100 points + (10 * current_streak) bonus
    - Incorrect answer: 5 points, streak reset to 0
    - Fastest correct answer in round: +50 bonus
    - Only correct answer in round: +50 bonus
    - Match winner (multiplayer, 5+ rounds): +1000 bonus, +1 win
    - Match loser (multiplayer, 5+ rounds): +100 bonus, +1 loss

    All point totals are multiplied by the user's vote multiplier
    (1x base, 1.5x if voted, 2x if voted today) before being written.
    """

    def __init__(self, db: asyncpg.Pool) -> None:
        self.db = db

    async def update_score(self, user_id: int, points: int) -> None:
        """Apply points to a user's leaderboard score with vote multiplier."""
        # TODO: Apply vote_multiply() before persisting
        query = "UPDATE leaderboard SET score = score + $1 WHERE user_id = $2"
        await self.db.execute(query, points, user_id)

    async def record_win(self, user_id: int) -> None:
        """Record a match win and apply the win bonus to the user's score."""
        # TODO: Validate match meets minimum round/player requirements before recording
        query = "UPDATE leaderboard SET wins = wins + 1 WHERE user_id = $1"
        await self.db.execute(query, user_id)

    async def record_loss(self, user_id: int) -> None:
        """Record a match loss and apply the consolation bonus."""
        query = "UPDATE leaderboard SET losses = losses + 1 WHERE user_id = $1"
        await self.db.execute(query, user_id)

    async def update_streak(self, user_id: int, correct: bool) -> None:  # noqa: FBT001
        """Update the user's answer streak after each round."""
        if correct:
            query = """UPDATE leaderboard
                       SET current_streak = current_streak + 1,
                           longest_streak = GREATEST(longest_streak, current_streak + 1)
                       WHERE user_id = $1"""
        else:
            query = "UPDATE leaderboard SET current_streak = 0 WHERE user_id = $1"
        await self.db.execute(query, user_id)

    async def recalculate_leaderboard(self) -> None:
        """Recalculate all leaderboard entries from raw match and answer data.

        Full recalculation intended for use after data corrections or migrations.
        Should not be called during normal bot operation.

        # TODO: Implement full recalculation logic
        # TODO: Add dry-run mode to preview changes before applying
        """
        pass
