# Long-context pricing

**Question:** what does stuffing a large context into one call cost compared with retrieval?

**Prices:** Gemini 4 Argon on Vertex AI, global endpoint, list prices from 1 December 2026, read from the [Vertex AI pricing page](https://cloud.google.com/vertex-ai/generative-ai/pricing) on 27 November 2026: $4 input / $20 output per 1M tokens, $7.20 / $36 when the input exceeds 200K tokens, cache reads $0.20 / $0.36. Per the page, once input exceeds 200K tokens, all tokens in the call bill at the long-context rate. 1K output tokens per call. Prices change; check the page before relying on these.

```
case                                      $/call  $/day @10k      $/30d
RAG: 8K retrieved context                 0.0520         520     15,600
Stuffed: 190K context                     0.7800       7,800    234,000
Stuffed: 210K context (+10.5%)            1.5480      15,480    464,400
Stuffed: 800K context                     5.7960      57,960  1,738,800
Stuffed 800K, 790K cached prefix          0.3924       3,924    117,720
RAG 8K, 6K cached system prefix           0.0292         292      8,760

190K to 210K: input +10.5%, cost +98.5%
800K stuffed vs 8K RAG: 111x
```

**Takeaway:** keep retrieval, enforce a token budget below the long-context threshold in the request path, and alert on calls that cross it. Caching helps only while the prefix stays identical.
