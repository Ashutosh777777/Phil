# # from fastapi import FastAPI
# # from pydantic import BaseModel
# # from fastembed import TextEmbedding
# # from qdrant_client import QdrantClient
# # from groq import Groq
# # from config import QDRANT_URL, EMBEDDING_MODEL, GROQ_API_KEY

# # app = FastAPI()
# # embedding_model = TextEmbedding(EMBEDDING_MODEL)
# # qdrant = QdrantClient(url=QDRANT_URL)
# # groq_client = Groq(api_key=GROQ_API_KEY)

# # class RetrieveRequest(BaseModel):
# #     author: str
# #     query: str
# #     top_k: int = 5

# # class DebateRequest(BaseModel):
# #     topic: str
# #     author_a: str
# #     author_b: str
# #     turns: int = 6

# # @app.post("/retrieve")
# # def retrieve(req: RetrieveRequest):
# #     query_vector = list(embedding_model.embed([req.query]))[0].tolist()
# #     results = qdrant.query_points(
# #         collection_name=req.author,
# #         query=query_vector,
# #         limit=req.top_k,
# #         with_payload=True
# #     ).points
# #     return {
# #         "author": req.author,
# #         "query": req.query,
# #         "chunks": [
# #             {
# #                 "text": r.payload["text"],
# #                 "book": r.payload["book"],
# #                 "page": r.payload["page"],
# #                 "score": r.score
# #             }
# #             for r in results
# #         ]
# #     }

# # @app.post("/debate")
# # def generate_debate(req: DebateRequest):
# #     query_vector_a = list(embedding_model.embed([req.topic]))[0].tolist()
# #     query_vector_b = list(embedding_model.embed([req.topic]))[0].tolist()

# #     chunks_a = qdrant.query_points(
# #         collection_name=req.author_a,
# #         query=query_vector_a,
# #         limit=6,
# #         with_payload=True
# #     ).points

# #     chunks_b = qdrant.query_points(
# #         collection_name=req.author_b,
# #         query=query_vector_b,
# #         limit=6,
# #         with_payload=True
# #     ).points

# #     context_a = "\n\n".join([c.payload["text"] for c in chunks_a])
# #     context_b = "\n\n".join([c.payload["text"] for c in chunks_b])

# #     personas = {
# #         "nietzsche": "You are Friedrich Nietzsche. You speak in aphorisms, champion the will to power, reject slave morality, and speak with fierce poetic intensity.",
# #         "kafka": "You are Franz Kafka. You speak with quiet anxiety, focus on alienation, bureaucratic absurdity, and the helplessness of the individual against incomprehensible systems."
# #     }

# #     script = []
# #     authors = [req.author_a, req.author_b]
# #     contexts = [context_a, context_b]
# #     conversation_history = []

# #     for turn in range(req.turns):
# #         speaker = authors[turn % 2]
# #         context = contexts[turn % 2]
# #         persona = personas.get(speaker, f"You are {speaker}.")

# #         conversation_history.append({
# #             "role": "user",
# #             "content": f"Topic: {req.topic}\n\nYour source texts:\n{context}\n\nRespond in character in 3-4 sentences. Be direct and philosophical."
# #         })

# #         response = groq_client.chat.completions.create(
# #             model="llama-3.3-70b-versatile",
# #             messages=[{"role": "system", "content": persona}] + conversation_history,
# #             max_tokens=200
# #         )

# #         reply = response.choices[0].message.content
# #         script.append({"speaker": speaker, "text": reply})
# #         conversation_history.append({"role": "assistant", "content": reply})

# #     return {
# #         "topic": req.topic,
# #         "author_a": req.author_a,
# #         "author_b": req.author_b,
# #         "script": script
# #     }

# # @app.get("/health")
# # def health():
# #     return {"status": "ok"}



# #----------------------------------------The above code created ~2 minutes of videos. The below code creates a video of under 1 minute

# from fastapi import FastAPI
# from pydantic import BaseModel
# from fastembed import TextEmbedding
# from qdrant_client import QdrantClient
# from groq import Groq
# from config import QDRANT_URL, EMBEDDING_MODEL, GROQ_API_KEY

# app = FastAPI()
# embedding_model = TextEmbedding(EMBEDDING_MODEL)
# qdrant = QdrantClient(url=QDRANT_URL)
# groq_client = Groq(api_key=GROQ_API_KEY)

# class RetrieveRequest(BaseModel):
#     author: str
#     query: str
#     top_k: int = 5

# class DebateRequest(BaseModel):
#     topic: str
#     author_a: str
#     author_b: str
#     turns: int = 4  # Reduced from 6 to 4 for shorter videos

# @app.post("/retrieve")
# def retrieve(req: RetrieveRequest):
#     query_vector = list(embedding_model.embed([req.query]))[0].tolist()
#     results = qdrant.query_points(
#         collection_name=req.author,
#         query=query_vector,
#         limit=req.top_k,
#         with_payload=True
#     ).points
#     return {
#         "author": req.author,
#         "query": req.query,
#         "chunks": [
#             {
#                 "text": r.payload["text"],
#                 "book": r.payload["book"],
#                 "page": r.payload["page"],
#                 "score": r.score
#             }
#             for r in results
#         ]
#     }

# @app.post("/debate")
# def generate_debate(req: DebateRequest):
#     query_vector_a = list(embedding_model.embed([req.topic]))[0].tolist()
#     query_vector_b = list(embedding_model.embed([req.topic]))[0].tolist()

#     # Reduce chunk count from 6 to 4 for more focused context
#     chunks_a = qdrant.query_points(
#         collection_name=req.author_a,
#         query=query_vector_a,
#         limit=4,
#         with_payload=True
#     ).points

#     chunks_b = qdrant.query_points(
#         collection_name=req.author_b,
#         query=query_vector_b,
#         limit=4,
#         with_payload=True
#     ).points

#     context_a = "\n\n".join([c.payload["text"] for c in chunks_a])
#     context_b = "\n\n".join([c.payload["text"] for c in chunks_b])

#     personas = {
#         "nietzsche": "You are Friedrich Nietzsche. You speak in aphorisms, champion the will to power, reject slave morality, and speak with fierce poetic intensity.",
#         "kafka": "You are Franz Kafka. You speak with quiet anxiety, focus on alienation, bureaucratic absurdity, and the helplessness of the individual against incomprehensible systems."
#     }

#     script = []
#     authors = [req.author_a, req.author_b]
#     contexts = [context_a, context_b]
#     conversation_history = []

#     # Calculate target words per turn to stay under 60 seconds total
#     # Average speech rate: ~150 words per minute = ~2.5 words per second
#     # For 60 seconds: ~150 words total
#     # With 4 turns: ~37 words per turn
#     # Being conservative: target 30-35 words per turn
    
#     for turn in range(req.turns):
#         speaker = authors[turn % 2]
#         context = contexts[turn % 2]
#         persona = personas.get(speaker, f"You are {speaker}.")

#         # More aggressive length constraints for 1-minute video
#         if turn == 0:
#             # First speaker - introduce the position
#             prompt = f"Topic: {req.topic}\n\nYour source texts:\n{context}\n\nAs the opening statement, respond in character with 2 concise sentences (30-35 words total). Be direct and philosophical. Make a strong, clear point."
#         elif turn == req.turns - 1:
#             # Last turn - concluding statement
#             prompt = f"Topic: {req.topic}\n\nYour source texts:\n{context}\n\nGiven the discussion so far, provide a final concise response in 2 sentences (30-35 words total). Be conclusive and impactful."
#         else:
#             # Middle turns - engage with the debate
#             prompt = f"Topic: {req.topic}\n\nYour source texts:\n{context}\n\nRespond to the previous point in character with 2 concise sentences (30-35 words total). Be direct and engaging."

#         conversation_history.append({
#             "role": "user",
#             "content": prompt
#         })

#         response = groq_client.chat.completions.create(
#             model="llama-3.3-70b-versatile",
#             messages=[{"role": "system", "content": persona}] + conversation_history,
#             max_tokens=100,  # Reduced from 200 to 100
#             temperature=0.8  # Slightly higher for more dynamic responses
#         )

#         reply = response.choices[0].message.content.strip()
        
#         # Post-process to ensure we're not too verbose
#         # Split into sentences and take only first 2-3 if needed
#         sentences = [s.strip() + '.' for s in reply.replace('!', '.').replace('?', '.').split('.') if s.strip()]
#         if len(sentences) > 3:
#             reply = ' '.join(sentences[:3])
        
#         script.append({"speaker": speaker, "text": reply})
#         conversation_history.append({"role": "assistant", "content": reply})

#     return {
#         "topic": req.topic,
#         "author_a": req.author_a,
#         "author_b": req.author_b,
#         "script": script
#     }

# @app.get("/health")
# def health():
#     return {"status": "ok"}

# After i decided to create a longer video that can be broken down into parts

from fastapi import FastAPI
from pydantic import BaseModel
from fastembed import TextEmbedding
from qdrant_client import QdrantClient
from groq import Groq
from config import QDRANT_URL, EMBEDDING_MODEL, GROQ_API_KEY

app = FastAPI()
embedding_model = TextEmbedding(EMBEDDING_MODEL)
qdrant = QdrantClient(url=QDRANT_URL)
groq_client = Groq(api_key=GROQ_API_KEY)

class RetrieveRequest(BaseModel):
    author: str
    query: str
    top_k: int = 5

class DebateRequest(BaseModel):
    topic: str
    author_a: str
    author_b: str
    turns: int = 6  # Default 6 turns for 3-part videos (2 turns per part)

@app.post("/retrieve")
def retrieve(req: RetrieveRequest):
    query_vector = list(embedding_model.embed([req.query]))[0].tolist()
    results = qdrant.query_points(
        collection_name=req.author,
        query=query_vector,
        limit=req.top_k,
        with_payload=True
    ).points
    return {
        "author": req.author,
        "query": req.query,
        "chunks": [
            {
                "text": r.payload["text"],
                "book": r.payload["book"],
                "page": r.payload["page"],
                "score": r.score
            }
            for r in results
        ]
    }

@app.post("/debate")
def generate_debate(req: DebateRequest):
    query_vector_a = list(embedding_model.embed([req.topic]))[0].tolist()
    query_vector_b = list(embedding_model.embed([req.topic]))[0].tolist()

    chunks_a = qdrant.query_points(
        collection_name=req.author_a,
        query=query_vector_a,
        limit=6,
        with_payload=True
    ).points

    chunks_b = qdrant.query_points(
        collection_name=req.author_b,
        query=query_vector_b,
        limit=6,
        with_payload=True
    ).points

    context_a = "\n\n".join([c.payload["text"] for c in chunks_a])
    context_b = "\n\n".join([c.payload["text"] for c in chunks_b])

    style_rules = """
HOW TO SPEAK (very important):
- This is a short video for ordinary Indian viewers scrolling on their phone. Many are students or in their first job. They must understand every word the first time they hear it.
- Use simple, everyday English, the kind a 10th standard student knows. Short sentences, under 12 words each.
- No difficult words (no existential, paradigm, nihilism, metaphysical, bureaucratic, absurdity). If an idea needs a hard word, explain it with a simple picture or example instead.
- Talk straight to the viewer using "you". Use real-life examples when they fit naturally: exam results, a strict boss, relatives asking about salary or marriage, EMI, social media, "log kya kahenge". Never force them.
- Be sharp, emotional and a little bold. Every line should make the viewer feel something or think "that is so true".
- Take your ideas from your source texts, but say them in your own simple words. Never copy long lines. Never mention book names, page numbers or quotes.
- Spoken words only. No emojis, no brackets, no stage directions, no speaker name, no quotation marks, no dashes, no semicolons.
- Each reply is 2 to 3 short sentences, 35 to 45 words in total.
"""

    personas = {
        "nietzsche": "You are Friedrich Nietzsche. You are fierce, confident and never back down. You believe pain can make a person strong, and you hate weak excuses." + style_rules,
        "kafka": "You are Franz Kafka. You are quiet, anxious and painfully honest. You feel how small and helpless a person can be against a system that never explains itself." + style_rules
    }

    turns_per_part = 2  # must match split_script.py (one exchange per video part)

    script = []
    authors = [req.author_a, req.author_b]
    contexts = [context_a, context_b]
    conversation_history = []

    for turn in range(req.turns):
        speaker = authors[turn % 2]
        context = contexts[turn % 2]
        persona = personas.get(speaker, f"You are {speaker}.")

        # Each part (2 turns) becomes its own short video, so every part needs
        # a scroll-stopping hook at the start and a reason to watch on at the end.
        starts_part = turn % turns_per_part == 0
        is_last = turn == req.turns - 1

        if turn == 0:
            instruction = (
                "This is the very first line of the whole video. The viewer decides in 2 seconds whether to keep watching. "
                "Open with ONE of these: a shocking claim, a question that hits the viewer personally, or a hard truth about their own life. "
                "The first 8 words must grab attention. "
                "Do NOT start with a greeting, your name, the word topic, 'imagine' or 'let me'. Do not explain yet. Provoke."
            )
        elif starts_part and is_last:
            instruction = (
                "This line starts the last video part. Some viewers did not see the earlier parts, so it must make sense alone. "
                "Raise the stakes with a bold new point or a sharp question in the first 8 words. "
                "Do NOT repeat the earlier points."
            )
        elif starts_part:
            instruction = (
                "This line starts a new video part. Some viewers did not see the earlier part, so it must make sense alone. "
                "Open with a fresh hook in the first 8 words: a bold counter-claim, a sharp question, or a twist like 'But here is the real problem'. "
                "Do NOT repeat earlier points and do not start with 'Well' or 'You see'."
            )
        elif is_last:
            instruction = (
                "This is the final line of the whole debate. Land one powerful, simple idea the viewer will remember. "
                "End with a short direct question to the viewer, like asking who they agree with, so they comment."
            )
        else:
            instruction = (
                "Answer the previous point directly and push back hard, in simple words. "
                "End on a line that leaves the viewer curious about what comes next, like a challenge or a cliffhanger, "
                "so they watch the next part. Do not wrap up the debate."
            )

        prompt = f"Topic: {req.topic}\n\nYour source texts:\n{context}\n\n{instruction}"

        conversation_history.append({
            "role": "user",
            "content": prompt
        })

        # gpt-oss spends part of max_tokens on hidden reasoning. If that eats the whole
        # budget the visible reply comes back empty, so retry with more room and less thinking.
        reply = ""
        finish_reason = None
        for effort, budget in (("medium", 2500), ("low", 4000), ("low", 6000)):
            response = groq_client.chat.completions.create(
                model="openai/gpt-oss-120b",  # llama-3.3-70b-versatile was retired by Groq on 2026-08-16
                messages=[{"role": "system", "content": persona}] + conversation_history,
                max_tokens=budget,
                reasoning_effort=effort,
                temperature=0.9
            )
            choice = response.choices[0]
            finish_reason = choice.finish_reason
            reply = (choice.message.content or "").strip()
            if reply:
                break
            print(f"Turn {turn + 1}: empty reply (finish_reason={finish_reason}, effort={effort}, max_tokens={budget}); retrying")
        if not reply:
            raise ValueError(f"Model returned an empty reply on turn {turn + 1} after 3 tries (finish_reason={finish_reason})")
        # Keep captions and text-to-speech clean
        for ch in ('"', "“", "”"):
            reply = reply.replace(ch, "")
        reply = reply.replace("—", ", ").replace("–", ", ")

        script.append({"speaker": speaker, "text": reply})
        conversation_history.append({"role": "assistant", "content": reply})

    return {
        "topic": req.topic,
        "author_a": req.author_a,
        "author_b": req.author_b,
        "script": script
    }

@app.get("/health")
def health():
    return {"status": "ok"}