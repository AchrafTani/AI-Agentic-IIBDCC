"""
Conversation memory management.
"""

from typing import List


class ConversationMemory:
    """
    Simple conversation memory.
    """

    def __init__(self):
        self.history: List[str] = []

    def add(self, message: str):
        """
        Add a message to memory.
        """
        self.history.append(message)

    def get(self) -> List[str]:
        """
        Return conversation history.
        """
        return self.history

    def clear(self):
        """
        Clear memory.
        """
        self.history.clear()


memory = ConversationMemory()