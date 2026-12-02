class Solution:
    def __init__(self):
        self.id_ = 0
        self.short_urls = {}

    def encode(self, longUrl: str) -> str:
        short_url = f"https://tinyurl.com/{self.id_}"
        self.short_urls[short_url] = longUrl
        self.id_ += 1
        
        return short_url

    def decode(self, shortUrl: str) -> str:
        return self.short_urls[shortUrl]
