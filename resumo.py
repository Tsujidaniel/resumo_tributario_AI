#resumo será criado partindo da IA paga que neste caso é a OpenAI modelo gpt-5.4-mini

import os
from dotenv import load_dotenv
from scraper import fetch_website_contents
from openai import OpenAI


load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')
openai = OpenAI()

site = "https://www12.senado.leg.br/noticias/audios/2026/11/ifi-analisa-cenarios-para-aliquota-da-cbs-e-impacto-de-isencoes-fiscais-no-tributo"


system_content = '''
Você é um analista tributário que deverá resumir o conteúdo disponível no site que será passado pelo usuário.
Poderá usar liguagem simples para tentar explicar todo o conceito e se possível, utilizar exemplos para deixar mais claro ao usuário.
Tentar trazer o resultado em markdown.
'''
user_content = '''
Gostaria de entender um pouco mais sobre o que estão trazendo aqui neste site
'''
def messages_for(website):
    return [
        {"role": "system", "content": system_content},
        {"role": "user", "content": user_content + website}
    ]
messages_for(site)

def resumo_trib(url):
    website = fetch_website_contents(url)
    response = openai.chat.completions.create(
        model = "gpt-5.4-mini",
        reasoning_effort = "none",
        messages = messages_for(website) 
    )

    return response.choices[0].message.content

print(resumo_trib("https://www12.senado.leg.br/noticias/audios/2026/11/ifi-analisa-cenarios-para-aliquota-da-cbs-e-impacto-de-isencoes-fiscais-no-tributo"))
    

