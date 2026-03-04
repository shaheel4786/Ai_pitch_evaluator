def generate_report(market, business, competition, risk, score, recommendations):

    report = f"""

STARTUP PITCH EVALUATION REPORT

Market Opportunity
{market}

Business Model
{business}

Competition
{competition}

Risk Assessment
{risk}

Investor Readiness Score
{score}/100

Recommendations
"""

    for r in recommendations:
        report += f"- {r}\n"

    return report