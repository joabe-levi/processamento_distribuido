from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

from .data_summary import BankingDataSummaryService
from llm.models import Llm


class LLMOverviewService:

    def generate_overview(self):
        summary = BankingDataSummaryService.build()

        prompt = PromptTemplate(
            input_variables=list(summary.keys()),
            template="""
                Você é um analista de dados sênior focado em tomada de decisão executiva.

                Com base exclusivamente nos dados fornecidos, gere UM insight estratégico,
                claro e acionável, no formato abaixo.

                REGRAS:
                - NÃO use placeholders genéricos (ex: data atual, nome do analista).
                - NÃO invente dados que não estejam explícitos.
                - Seja direto, objetivo e orientado à decisão.
                - Use linguagem executiva, não acadêmica.

                FORMATO OBRIGATÓRIO:

                ### 🧠 Insight Executivo

                **📊 Observação**
                (Descreva o principal padrão relevante encontrado nos dados.)

                **🔍 Causa Provável**
                (Explique, de forma plausível, por que esse padrão ocorre.)

                **💥 Impacto**
                (Explique o risco ou oportunidade para o negócio.)

                **✅ Ação Recomendada**
                (Sugira UMA ação clara e prática baseada nos dados.)

                DADOS DISPONÍVEIS:
                - Total de registros: {total_records}
                - Taxa geral de conversão: {conversion_rate}%

                Distribuição por educação:
                {education_distribution}

                Distribuição por idade:
                {age_distribution}

            """
        )

        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.3
        )

        response = llm.invoke(prompt.format(**summary))

        usage = getattr(response, "usage_metadata", {}) or {}

        tokens_used = usage.get("total_tokens")
        input_tokens = usage.get("input_tokens")
        output_tokens = usage.get("output_tokens")

        insight = Llm.objects.create(
            title="Overview Inteligente dos Clientes",
            content=response.content,
            model_name="gemini-1.5-flash",
            tokens_used=tokens_used
        )

        return insight
 