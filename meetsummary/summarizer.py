"""Meeting summarization using Groq LLM."""

from groq import Groq


SUMMARY_PROMPT = """Tu es quelqu'un qui prend des notes détaillées pendant une réunion.

À partir de la transcription suivante, génère des notes complètes comme si tu avais assisté à la réunion et noté tout ce qui était important. Utilise des tirets (-) pour les bullet points.

Format attendu :

# Notes de réunion

## Contexte
- De quoi parle cette réunion en 2-3 lignes

## Points discutés

### [Sujet 1]
- Point détaillé
- Point détaillé
- Ce qu'a dit [Prénom] si mentionné
- etc.

### [Sujet 2]
- ...

(Continue avec tous les sujets abordés)

## Décisions prises
- Décision 1
- Décision 2
- ...

## Questions en suspens
- Question ou point non résolu
- ...

## Actions à faire
- [Prénom si mentionné] : action à réaliser
- ...

## Prochaines étapes
- Ce qui est prévu pour la suite

---

IMPORTANT : Sois exhaustif. Note tout ce qui a été dit d'important, les arguments avancés, les avis des différentes personnes, les exemples donnés. C'est une prise de notes complète, pas un résumé court.

TRANSCRIPTION :
{transcription}
"""


def summarize(client: Groq, transcription: str, model: str = "llama-3.3-70b-versatile") -> str:
    """
    Generate a meeting summary from transcription.

    Args:
        client: Groq client instance
        transcription: The transcribed meeting text
        model: LLM model to use for summarization

    Returns:
        Structured meeting summary
    """
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": SUMMARY_PROMPT.format(transcription=transcription)
            }
        ],
        temperature=0.3,
        max_tokens=4096,
    )

    return response.choices[0].message.content
