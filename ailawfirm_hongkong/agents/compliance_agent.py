"""compliance_agent — Hong Kong conduct + personal-data + AML keyword firewall.
PROVENANCE: CITED:10-bar-rule-publicity-solicitation.md, 04-statute-data-protection.md, 27-anti-money-laundering-obligations.md"""

from ailawfirm_hongkong.core.ontology import HongKongConductRule


def handle(payload: str) -> dict:
    p = payload.lower()
    flags = []
    if any(k in p for k in ["solicit", "advertis", "promot", "touting"]):
        flags.append(
            {
                "rule": HongKongConductRule.SOL_PRACTICE_PROMOTION_CODE.value,
                "concern": "potential practice-promotion issue (publicity / solicitation / touting)",
                "research_ref": "10-bar-rule-publicity-solicitation.md",
            }
        )
    if "pdpa" in p or "personal data" in p or "data breach" in p:
        flags.append(
            {
                "rule": "Personal-data compliance",
                "concern": "personal-data compliance check needed",
                "research_ref": "04-statute-data-protection.md",
            }
        )
    if "aml" in p or "kyc" in p or "money laundering" in p or "proliferation" in p:
        flags.append(
            {
                "rule": "AML obligations",
                "concern": "AML check needed",
                "research_ref": "27-anti-money-laundering-obligations.md",
            }
        )
    if "client money" in p or "accounts" in p or "trust account" in p:
        flags.append(
            {
                "rule": HongKongConductRule.SOL_ACCOUNTS_RULES.value,
                "concern": "Solicitors' Accounts Rules — compliance gate per research summary",
                "research_ref": "44-bar-rule-client-money.md",
            }
        )
    return {
        "agent": "compliance_agent",
        "status": "v0.1 — keyword firewall (Hong Kong-specific (split profession))",
        "flags": flags,
    }
