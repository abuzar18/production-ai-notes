"""Cost per call for Gemini 4 Argon on Vertex AI, global, prices from 1 Dec 2026
(cloud.google.com/vertex-ai/generative-ai/pricing, read 27 Nov 2026).
Rule on the page: if input context > 200K tokens, ALL tokens (input+output) bill at long-context rates.
"""
STD  = dict(inp=4.00, cache=0.20, out=20.00)   # $ per 1M tokens
LONG = dict(inp=7.20, cache=0.36, out=36.00)
def cost(inp, out=1000, cached=0):
    r = LONG if inp > 200_000 else STD
    return ((inp-cached)*r['inp'] + cached*r['cache'] + out*r['out'])/1e6
cases = [
 ("RAG: 8K retrieved context",           8_000, 0),
 ("Stuffed: 190K context",             190_000, 0),
 ("Stuffed: 210K context (+10.5%)",    210_000, 0),
 ("Stuffed: 800K context",             800_000, 0),
 ("Stuffed 800K, 790K cached prefix",  800_000, 790_000),
 ("RAG 8K, 6K cached system prefix",     8_000, 6_000),
]
Q = 10_000  # calls per day
print(f"{'case':38s} {'$/call':>9s} {'$/day @10k':>11s} {'$/30d':>10s}")
for name, inp, c in cases:
    x = cost(inp, cached=c)
    print(f"{name:38s} {x:9.4f} {x*Q:11,.0f} {x*Q*30:10,.0f}")
a, b = cost(190_000), cost(210_000)
print(f"\n190K to 210K: input +{(210-190)/190:.1%}, cost +{b/a-1:.1%}")
print(f"800K stuffed vs 8K RAG: {cost(800_000)/cost(8_000):.0f}x")
