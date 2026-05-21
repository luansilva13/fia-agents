from duckduckgo_search import DDGS


def web_search(query):

    textos = []

    try:

        with DDGS() as ddgs:

            results = ddgs.text(
                query,
                max_results=3
            )

            for r in results:

                body = r.get(
                    "body",
                    ""
                )

                textos.append(body)

        return "\n".join(textos)

    except Exception as e:

        return f"Erro na busca: {str(e)}"


def calculadora(expressao):

    try:

        return str(eval(expressao))

    except Exception:

        return "Erro no cálculo"