from agent.tools import retrieve_policy, summarize_text, extract_risks

class MacysAIAgent:

    def run(self, query: str) -> str:
        query_lower = query.lower()
        policy = retrieve_policy(query)

        if "summarize" in query_lower:
            return summarize_text(policy)

        if "risk" in query_lower:
            return extract_risks(policy)

        return f"Answer based on policy: {policy}"
