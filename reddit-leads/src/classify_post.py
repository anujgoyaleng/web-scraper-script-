import requests
import json
from src.config import LLM_BASE_URL, LLM_MODEL

SYSTEM_PROMPT = """You are an Intent Classification AI.

Your job: Decide whether a Reddit post is seeking technical help or looking to hire someone to build software, an app, a website, or any tech-related product.

Output ONLY JSON in this format:
{
  "intent": "yes" or "no",
  "confidence": 0-100,
  "reason": "short explanation"
}

Classify as "yes" if:
- The user needs a developer
- The user wants to build something technical
- The user is asking for coding help
- The user seeks a technical partner
- The post mentions hiring, building, or technical support

Classify as "no" if:
- It is general discussion
- Asking opinion, news, theory, memes
- Not requesting help, service, or developer work
"""

class PostClassifier:
    def __init__(self):
        self.api_url = f"{LLM_BASE_URL}/chat/completions"
        self.model = LLM_MODEL

    def classify(self, post_text):
        """
        Sends the post text to the LLM for classification.
        Returns a dict with intent, confidence, and reason.
        """
        try:
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": post_text}
                ],
                "stream": False,
                "temperature": 0.1,
                "response_format": {"type": "json_object"} # Enable JSON mode if supported
            }
            
            response = requests.post(self.api_url, json=payload, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                content = result['choices'][0]['message']['content']
                # Parse JSON from content
                try:
                    data = json.loads(content)
                    return data
                except json.JSONDecodeError:
                    # Fallback if model didn't return pure JSON
                    print(f"Failed to parse LLM response as JSON: {content}")
                    return {"intent": "no", "confidence": 0, "reason": "LLM output error"}
            else:
                print(f"LLM API Error: {response.status_code} - {response.text}")
                return self._mock_classify(post_text) # Fallback to mock

        except Exception as e:
            print(f"Error calling LLM: {e}")
            return self._mock_classify(post_text)

    def _mock_classify(self, text):
        """
        Fallback simple classifier if LLM is unavailable.
        """
        text_lower = text.lower()
        if "hire" in text_lower or "pay" in text_lower or "budget" in text_lower:
             return {"intent": "yes", "confidence": 80, "reason": "Mock classifier: Detected hiring keywords (fallback)"}
        return {"intent": "no", "confidence": 0, "reason": "Mock classifier: No obvious signal (fallback)"}

if __name__ == "__main__":
    classifier = PostClassifier()
    sample_text = "I need a developer to build a React app. Budget is $500."
    print(classifier.classify(sample_text))
