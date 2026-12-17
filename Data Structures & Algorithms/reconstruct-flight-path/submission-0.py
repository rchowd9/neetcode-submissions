from typing import List
from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        """
        Reconstructs the itinerary from a list of flight tickets.
        Each ticket is [from, to], and the itinerary must start from 'JFK'
        and be lexicographically smallest among all valid itineraries.
        """
        # Build adjacency list (graph) with destinations sorted in reverse order
        graph = defaultdict(list)
        for src, dst in sorted(tickets, reverse=True):
            graph[src].append(dst)

        route = []  # This will store the final itinerary in reverse

        def dfs(airport: str):
            # Visit all destinations from current airport
            while graph[airport]:
                next_airport = graph[airport].pop()
                dfs(next_airport)
            route.append(airport)  # Append when no more outgoing edges

        dfs("JFK")  # Start from JFK
        return route[::-1]  # Reverse to get correct order

# Example usage
if __name__ == "__main__":
    tickets = [
        ["MUC", "LHR"],
        ["JFK", "MUC"],
        ["SFO", "SJC"],
        ["LHR", "SFO"]
    ]
    sol = Solution()
    itinerary = sol.findItinerary(tickets)
    print("Itinerary:", itinerary)
