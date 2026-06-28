"""Tests for the trivia system."""

import pytest

from flanders.models.trivia.match import TriviaMatch
from flanders.models.trivia.round import TriviaRound


# TODO: Add test fixtures for TriviaCategory (SimpsonsTrivia, FuturamaTrivia)
# TODO: Add integration tests for TriviaDB (requires live PostgreSQL connection)
# TODO: Add tests for leaderboard ranking logic


class TestTriviaRound:
    def test_round_starts_empty(self):
        # TODO: Implement round fixture and assert answers == 0
        pass

    def test_correct_answer_logged(self):
        # TODO: Mock TriviaAnswer and verify is_correct tracked properly
        pass

    def test_elapsed_milliseconds(self):
        # TODO: Assert elapsed_milliseconds increases after answer submission
        pass


class TestTriviaMatch:
    def test_match_is_not_finished_on_start(self):
        # TODO: Initialize TriviaMatch and assert is_finished == False
        pass

    def test_force_end_sets_finished(self):
        # TODO: Call force_end_match() and assert is_finished == True
        pass
