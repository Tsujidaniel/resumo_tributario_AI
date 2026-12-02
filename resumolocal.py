#resumo será criado partindo da IA local instalada. Neste caso será o gemma4:26b

import os
from scraper import fetch_website_contents
from openai import OpenAI

openai = OpenAI(base_url="http://localhost:11434/v1", api_key="Ollama")

site = "https://www12.senado.leg.br/noticias/audios/2026/11/ifi-analisa-cenarios-para-aliquota-da-cbs-e-impacto-de-isencoes-fiscais-no-tributo"

system_content = '''Você é um analista tributário que deverá resumir o conteúdo disponível no site que será passado pelo usuário.
Poderá usar linguagem simples para tentar explicar todo o conceito e, se possível, utilizar exemplos para deixar mais claro ao usuário.
Tentar trazer o resultado em markdown.'''

user_content = '''Gostaria de entender um pouco mais sobre o que estão trazendo aqui neste site:\n\n
'''

def resumo_trib(website):
    return[
        {"role": "system", "content": system_content},
        {"role": "user", "content": user_content + website}
    ]

conteudo = fetch_website_contents(site)

resposta = openai.chat.completions.create(
    model = "gemma4:26b",
    messages = resumo_trib(conteudo)
)

print (resposta.choices[0].message.content)